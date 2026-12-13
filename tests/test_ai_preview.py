import io
import json
import os
from importlib.util import find_spec
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
from urllib.error import URLError

from ifba_ai.model_registry import DEFAULT_MODEL, MODELS
from ifba_ai.preview_catalog import CATALOG_URL, MAX_CATALOG_BYTES, available_models


class PreviewCatalogTests(unittest.TestCase):
    def test_public_catalog_excludes_unknown_and_unlisted_models(self):
        supported = next(model for model in MODELS if model != DEFAULT_MODEL)

        def opener(request, timeout):
            self.assertEqual(request.full_url, CATALOG_URL)
            self.assertEqual(request.get_method(), "GET")
            self.assertFalse(request.has_header("Authorization"))
            self.assertEqual(timeout, 8)
            return io.BytesIO(json.dumps({"data": [{"id": supported}, {"id": "other/model"}]}).encode())

        self.assertEqual(available_models(opener), (supported,))

    def test_invalid_or_unavailable_catalog_does_not_restore_old_options(self):
        for payload in (b"[]", b'{"data": [{}]}', b"x" * (MAX_CATALOG_BYTES + 1)):
            with self.subTest(size=len(payload)), self.assertRaisesRegex(ValueError, "NVIDIA indisponível"):
                available_models(lambda *_args, **_kwargs: io.BytesIO(payload))

        def disconnected(*_args, **_kwargs):
            raise URLError("detalhes da rede")

        with self.assertRaisesRegex(ValueError, "NVIDIA indisponível"):
            available_models(disconnected)

    def test_current_launcher_opens_redesign_without_duplicate_action(self):
        root = Path(__file__).resolve().parents[1]
        desktop = (root / "packaging/ifba-ai.desktop").read_text()
        self.assertIn("\nExec=/usr/bin/ifba-ai-ui\n", desktop)
        self.assertNotIn("[Desktop Action Classic]\n", desktop)
        self.assertNotIn("\nExec=/usr/bin/ifba-ai-ui --interface-classica\n", desktop)
        launcher = (root / "packaging/ifba-ai-ui").read_text()
        self.assertIn('-m ifba_ai.ui "$@"', launcher)
        self.assertTrue(launcher.strip().endswith('-m ifba_ai.ui_preview "$@"'))


@unittest.skipUnless(
    all(find_spec(module) for module in ("gi", "dbus", "markdown_it", "pygments"))
    and bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")),
    "requires GTK 3, Markdown packages and a graphical session",
)
class PreviewGtkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from ifba_ai.ui import Gio, Gtk
        cls.application = Gtk.Application(application_id="org.ifba.OS.Preview.Tests",
                                          flags=Gio.ApplicationFlags.NON_UNIQUE)
        cls.application.register()

    def setUp(self):
        from ifba_ai.ui_preview import PreviewWindow
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        config = patch.dict(os.environ, {"XDG_CONFIG_HOME": temporary.name})
        config.start()
        self.addCleanup(config.stop)
        self.window = PreviewWindow(self.application)
        self.window.show_all()
        self.addCleanup(self.window.destroy)

    def test_untrusted_markdown_is_plain_local_content(self):
        from ifba_ai.preview_messages import MARKDOWN, SyntaxTreeNode, code_markup, inline_markup

        source = '# <b>literal</b> [rótulo](https://example.org/)\n\n![alt](https://example.org/x.png)'
        nodes = SyntaxTreeNode(MARKDOWN.parse(source)).children
        markup = "".join(inline_markup(node.children) for node in nodes)
        self.assertIn("&lt;b&gt;literal&lt;/b&gt;", markup)
        self.assertIn("rótulo", markup)
        self.assertIn("alt", markup)
        self.assertNotIn("https:", markup)
        self.assertNotIn("<b>literal", markup)
        self.assertIn("&lt;", code_markup("print('x < y')", "python", True))

    def test_short_window_collapses_sidebar_and_preserves_manual_toggle(self):
        window = self.window
        size = Mock(width=854, height=429)
        window._adapt_sidebar(window, size)
        self.assertFalse(window.sidebar.get_reveal_child())
        self.assertFalse(window.home_mark.get_visible())
        self.assertFalse(window.home_subtitle.get_visible())
        window._toggle_sidebar()
        window._adapt_sidebar(window, size)
        self.assertTrue(window.sidebar.get_reveal_child())

    def test_priority_respects_custom_user_styles(self):
        from ifba_ai.ui_preview import Gtk, style_priority
        with tempfile.TemporaryDirectory() as directory:
            default = Path(directory) / "default"
            user = Path(directory) / "user"
            default.write_text("default")
            self.assertEqual(style_priority(user, default), Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
            user.write_text("default")
            self.assertGreater(style_priority(user, default), Gtk.STYLE_PROVIDER_PRIORITY_USER)
            user.write_text("custom!")
            self.assertEqual(style_priority(user, default), Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

    def test_light_suggestions_use_readable_text(self):
        from ifba_ai.ui import Gtk
        provider = Gtk.CssProvider()
        provider.load_from_path(str(Path(__file__).resolve().parents[1] / "packaging/ifba-ai-preview.css"))
        screen = self.window.get_screen()
        Gtk.StyleContext.add_provider_for_screen(screen, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        self.addCleanup(Gtk.StyleContext.remove_provider_for_screen, screen, provider)
        self.window.appearance_control.set_active_id("light")
        button = self.window.suggestions.get_children()[0].get_child()
        labels = button.get_child().get_children()[1].get_children()
        for widget in labels:
            color = widget.get_style_context().get_color(Gtk.StateFlags.NORMAL)
            self.assertLess(max(color.red, color.green, color.blue), 0.45)

    def test_primary_window_has_left_controls_and_header_actions(self):
        header = self.window.get_titlebar()
        self.assertTrue(header.get_show_close_button())
        self.assertEqual(header.get_decoration_layout(), "close,minimize,maximize:")
        tooltips = [widget.get_tooltip_text() for widget in header.get_children()]
        self.assertIn("Alternar barra lateral", tooltips)
        self.assertIn("Histórico de conversas", tooltips)

    def test_live_allows_interactive_demo_and_does_not_persist_appearance(self):
        window = self.window
        window.proxy = Mock()
        with patch.object(window, "_refresh_catalog") as refresh:
            window._on_service_status(False, True, True, DEFAULT_MODEL)
            refresh.assert_not_called()
        self.assertTrue(window.input.get_sensitive())
        self.assertTrue(window.suggestions.get_sensitive())
        self.assertFalse(window.data_button.get_sensitive())
        self.assertFalse(window.visual_button.get_sensitive())
        self.assertTrue(window.open_key.get_visible())
        window._suggest("Explique a fotossíntese")
        self.assertEqual(window.input.get_text(), "Explique a fotossíntese")
        self.assertTrue(window.send_button.get_sensitive())
        window.appearance_control.set_active_id("light")
        self.assertFalse(window.dark)
        self.assertFalse(window.appearance_file.exists())

    def test_configured_live_waits_for_catalog_and_uses_listed_models(self):
        window = self.window
        window.proxy = Mock()
        with patch.object(window, "_refresh_catalog") as refresh:
            window._on_service_status(True, True, True, DEFAULT_MODEL)
            refresh.assert_not_called()
        self.assertTrue(window.lookup_button.get_visible())
        with patch("ifba_ai.ui_preview.Thread") as worker:
            window.lookup_button.clicked()
            worker.return_value.start.assert_called_once()
        window.input.set_text("Olá")
        self.assertFalse(window.send_button.get_sensitive())
        window._catalog_loaded((DEFAULT_MODEL,), "")
        self.assertTrue(window.send_button.get_sensitive())
        self.assertFalse(window.open_key.get_visible())

    def test_catalog_retry_and_explicit_switch_after_service_failure(self):
        window = self.window
        window.proxy = Mock()
        window._on_service_error()
        self.assertTrue(window.retry_service_button.get_visible())
        window._on_service_status(True, True, False, DEFAULT_MODEL)
        self.assertFalse(window.retry_service_button.get_visible())
        window._catalog_loaded((), "Falha de rede")
        self.assertTrue(window.lookup_button.get_visible())
        other = next(item for item in MODELS if item != DEFAULT_MODEL)
        window._catalog_loaded((other,), "")
        window.proxy.SaveSettings.assert_not_called()
        window.proxy.GetSettings.return_value = json.dumps({"model_id": DEFAULT_MODEL})
        window.quick_model.set_active_id(other)
        self.assertEqual(window.saved_model, other)
        self.assertIn("permissão", window.model_hint.get_text())
        window.quick_model.set_active_id("")
        self.assertEqual(window.quick_model.get_active_id(), other)
        window.proxy.SaveSettings.assert_called_once()

    def test_rejected_async_send_preserves_draft(self):
        model = next(model for model in MODELS if model != DEFAULT_MODEL)

        class Proxy:
            def CreateConversation(self, _title, reply_handler, **_kwargs):
                reply_handler("test-conversation")

            def StartGeneration(self, _conversation, _prompt, error_handler, **_kwargs):
                error_handler()

            def ListMessages(self, _conversation, **_kwargs):
                return []

        window = self.window
        window.service_ready = window.configured = True
        window.saved_model = model
        window.catalog = (model,)
        window.proxy = Proxy()
        window.input.set_text("Minha pergunta")
        window._send_message()
        self.assertEqual(window.input.get_text(), "Minha pergunta")
        self.assertFalse(window.generating)
        self.assertIn("Não foi possível iniciar", window.status.get_text())
