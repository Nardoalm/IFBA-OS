import tempfile
import threading
import unittest
from pathlib import Path

from ifba_ai.paths import AppPaths
from ifba_ai.nvidia import MAX_RESPONSE_BYTES
from ifba_ai.service import AssistantService
from ifba_ai.settings import SettingsError


class FakeSecretStore:
    def __init__(self):
        self.get_calls = 0
        self.store_calls = 0
        self.delete_calls = 0

    def get(self):
        self.get_calls += 1
        return "test-only-key"

    def store(self, _secret):
        self.store_calls += 1

    def delete(self):
        self.delete_calls += 1


class FakeStreamingClient:
    def __init__(self):
        self.arguments = None

    def stream_chat(self, *arguments, **kwargs):
        self.arguments = arguments
        self.options = kwargs
        yield "Resposta "
        yield "de teste."


class FakeVisualStreamingClient(FakeStreamingClient):
    def stream_chat(self, *arguments, **kwargs):
        self.arguments = arguments
        self.options = kwargs
        yield '{"explanation":"Abra File.","next_step":"Escolha New Class.",'
        yield '"target_id":"control-1","confidence":0.9,"needs_confirmation":true}'


class OversizedStreamingClient(FakeStreamingClient):
    def stream_chat(self, *arguments, **kwargs):
        self.arguments = arguments
        self.options = kwargs
        yield "x" * (MAX_RESPONSE_BYTES + 1)


class GenerationTests(unittest.TestCase):
    def test_live_demo_runs_ephemerally_in_memory_without_persisting_to_disk(self):
        with tempfile.TemporaryDirectory() as home:
            marker = Path(home, "live-demo")
            marker.touch()
            paths = AppPaths(home=home, env={"HOME": home})
            secret_store = FakeSecretStore()
            client = FakeStreamingClient()
            events = []
            done = threading.Event()

            def emit(event, conversation_id, value):
                events.append((event, conversation_id, value))
                if event in ("finished", "failed"):
                    done.set()

            service = AssistantService(paths=paths, secret_store=secret_store, nvidia_client=client,
                                       emit=emit, live_demo_marker=marker)

            status = service.status()
            self.assertTrue(status["live_demo"])
            self.assertFalse(status["api_key_configured"])
            self.assertTrue(status["credential_store_available"])
            self.assertEqual(service.get_settings(), status["settings"])
            self.assertTrue(service.storage.in_memory)

            conversation_id = service.storage.create_conversation("Teste Live")
            service.start_generation(conversation_id, "Explique o conceito de algoritmo")
            self.assertTrue(done.wait(timeout=3))
            self.assertEqual(events[-1][0], "finished")
            self.assertTrue(any(event == "delta" for event, _, _ in events))
            messages = service.storage.list_messages(conversation_id)
            self.assertEqual([m["role"] for m in messages], ["user", "assistant"])
            self.assertIsNone(client.arguments)

            service.store_api_key("test-only-key")
            self.assertTrue(service.status()["api_key_configured"])
            done.clear()
            service.start_generation(conversation_id, "Continue com a NVIDIA")
            self.assertTrue(done.wait(timeout=3))
            self.assertEqual(events[-1][0], "finished")
            self.assertEqual(client.arguments[0], "test-only-key")
            self.assertEqual(service.storage.list_messages(conversation_id)[-1]["content"], "Resposta de teste.")
            service.delete_api_key()
            self.assertFalse(service.status()["api_key_configured"])
            service.save_settings('{"education_level":"avancado"}')
            with self.assertRaises(SettingsError):
                service.save_settings('{"context_max_messages":"inválido"}')
            self.assertEqual(service.get_settings()["education_level"], "avancado")
            with self.assertRaisesRegex(ValueError, "após instalar"):
                service.list_visible_windows()

            self.assertEqual(secret_store.get_calls, 0)
            self.assertEqual(secret_store.store_calls, 0)
            self.assertEqual(secret_store.delete_calls, 0)
            self.assertFalse(paths.settings.exists())
            self.assertFalse(paths.config.exists())
            self.assertFalse(paths.data.exists())
            self.assertFalse(paths.cache.exists())
            self.assertFalse(paths.database.exists())

    def test_generation_streams_and_persists_both_messages_per_user(self):
        with tempfile.TemporaryDirectory() as home:
            events = []
            done = threading.Event()

            def emit(event, conversation_id, value):
                events.append((event, conversation_id, value))
                if event in ("finished", "failed"):
                    done.set()

            client = FakeStreamingClient()
            service = AssistantService(
                paths=AppPaths(home=home, env={"HOME": home}),
                secret_store=FakeSecretStore(), nvidia_client=client, emit=emit,
            )
            conversation_id = service.storage.create_conversation("Java")
            service.start_generation(conversation_id, "Explique classes")
            self.assertTrue(done.wait(2), "generation worker did not finish")
            messages = service.storage.list_messages(conversation_id)
            self.assertEqual([message["role"] for message in messages], ["user", "assistant"])
            self.assertEqual(messages[1]["content"], "Resposta de teste.")
            self.assertEqual([event[0] for event in events], ["delta", "delta", "finished"])
            self.assertEqual(client.arguments[0], "test-only-key")
            self.assertEqual(client.arguments[1], "deepseek-ai/deepseek-v4.1-flash")
            self.assertEqual(client.arguments[2][-1]["content"], "Explique classes")
            self.assertEqual(client.arguments[5], "iniciante")
            self.assertIsNone(client.options["image_data_url"])
            self.assertTrue(Path(home, ".local/share/ifba-ai/assistant.sqlite3").exists())

    def test_service_rejects_oversized_chunk_from_any_streaming_client(self):
        with tempfile.TemporaryDirectory() as home:
            events = []
            done = threading.Event()

            def emit(event, conversation_id, value):
                events.append((event, conversation_id, value))
                if event in ("finished", "failed"):
                    done.set()

            service = AssistantService(
                paths=AppPaths(home=home, env={"HOME": home}),
                secret_store=FakeSecretStore(), nvidia_client=OversizedStreamingClient(), emit=emit,
            )
            conversation_id = service.storage.create_conversation("Limite")
            service.start_generation(conversation_id, "Teste de limite")
            self.assertTrue(done.wait(2), "generation worker did not finish")

            messages = service.storage.list_messages(conversation_id)
            self.assertEqual([message["role"] for message in messages], ["user"])
            self.assertEqual(events[-1][0], "failed")
            self.assertIn("limite permitido", events[-1][2])

    def test_cancel_visual_discards_unvalidated_partial_output(self):
        paused, resume, done = threading.Event(), threading.Event(), threading.Event()

        class SlowGuide:
            def stream_chat(self, *args, **kwargs):
                yield '{"explanation":"private'
                paused.set()
                resume.wait(2)

        with tempfile.TemporaryDirectory() as home:
            service = AssistantService(
                paths=AppPaths(home=home, env={"HOME": home}),
                secret_store=FakeSecretStore(), nvidia_client=SlowGuide(),
                emit=lambda event, cid, value: done.set() if value == "interrupted" else None,
            )
            cid = service.storage.create_conversation("Teste")
            service.start_visual_generation(cid, "Ajuda", "data:image/jpeg;base64,YQ==", '{"window_id":42}')
            self.assertTrue(paused.wait(2))
            self.assertTrue(service.cancel_generation())
            resume.set()
            self.assertTrue(done.wait(2))
            self.assertEqual([m["role"] for m in service.storage.list_messages(cid)], ["user"])

    def test_visual_generation_keeps_image_ephemeral_and_validates_control(self):
        with tempfile.TemporaryDirectory() as home:
            events = []
            done = threading.Event()
            def emit(event, conversation_id, value):
                events.append((event, conversation_id, value))
                if event in ("finished", "failed"):
                    done.set()
            client = FakeVisualStreamingClient()
            service = AssistantService(
                paths=AppPaths(home=home, env={"HOME": home}),
                secret_store=FakeSecretStore(), nvidia_client=client, emit=emit,
            )
            settings = service.settings.read()
            settings["model_id"] = "deepseek-ai/deepseek-v4.1-flash"
            service.settings.write(settings)
            conversation_id = service.storage.create_conversation("Eclipse")
            image = "data:image/jpeg;base64,YQ=="
            context = {"window_id": 42, "application": "eclipse", "controls": [
                {"id": "control-1", "role": "menu item", "name": "New Class", "bounds": [10, 20, 100, 30]}]}
            service.start_visual_generation(conversation_id, "Como crio uma classe?", image,
                                            __import__("json").dumps(context))
            self.assertTrue(done.wait(2), "visual generation worker did not finish")
            messages = service.storage.list_messages(conversation_id)
            self.assertEqual([message["role"] for message in messages], ["user", "assistant"])
            self.assertNotIn("data:image", " ".join(message["content"] for message in messages))
            self.assertIn(("guide", conversation_id,
                           '{"explanation": "Abra File.", "next_step": "Escolha New Class.", '
                           '"target_id": "control-1", "confidence": 0.9, "needs_confirmation": true}'), events)
            self.assertEqual(client.options["image_data_url"], image)


if __name__ == "__main__":
    unittest.main()
