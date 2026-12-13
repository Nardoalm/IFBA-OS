---
name: ifba-os-ai
description: Develop, debug, or audit IFBA AI in IFBA OS, including model selection, NVIDIA requests, UI, memory, retrieval, privacy, and tests.
---

# IFBA AI

The assistant is an optional educational feature. Inspect the current implementation and `docs/AI-ASSISTANT.md` and `docs/ARCHITECTURE.md` before assuming UI, provider, model, or memory behavior. Follow `AGENTS.md`; privacy and account isolation rules are mandatory.

## Trace the real path

Follow the user action through the active UI, settings, D-Bus interface, per-user service, model registry, provider client, stream/cancel handling, storage, packaging, and tests. Check the build script to confirm that edited files and dependencies reach the ISO. Distinguish the primary interface from any preview or prototype.

## Models and provider

- Treat three states separately: supported by the local client, listed by the public provider catalog, and authorized for the user's account. Catalog visibility is not proof of entitlement, image support, latency, price, or quality.
- Never switch a user's selected model silently. Make catalog refresh explicit or explain automatic network access clearly; bound requests with timeouts and response-size limits and provide retryable errors.
- Keep provider identifiers and request parameters grounded in current official documentation or observed responses. Do not log credentials, sensitive prompts, or raw provider error bodies.
- Test absent/invalid credentials, inaccessible and unknown models, rate limiting, server/network errors, slow streams, large responses, cancellation, and service recovery. Make real authenticated requests only if the user has configured a key and the request is necessary.

## Memory and retrieval

- Preserve per-user storage, Secret Service credentials, opt-in memory, bounded context, retention, inspection/export/deletion, and explicit consent for screenshots or remote data sharing.
- The current documented baseline is SQLite with local lexical memory retrieval. Do not add a vector database by default. First define a concrete retrieval use case and evaluate lexical search and SQLite FTS5 against a small, permissioned test corpus.
- Add embeddings/vector search only when measured retrieval quality justifies added disk/RAM/CPU, model downloads or network calls, dependency maintenance, and ARM64/AMD64 packaging. Document data flow, source attribution, deletion/reindex behavior, and whether text leaves the device.
- Never index a user's home, credentials, browser data, SUAP/AVA private APIs, or other users' files automatically. Ingestion must be user-selected and reversible.

## UI and verification

Keep the experience coherent with KDE Plasma while preserving keyboard use, focus, contrast, scaling, user GTK settings, and reduced motion. Prefer fixing the active interface and reusing the existing service/data contract over duplicating backends. Make loading, empty, error, offline, and Live-demo states explicit.

Add regression tests for changed behavior. Validate in the target guest when available and report whether evidence is mocked, source-level, real UI, or real provider. Keep `docs/AI-ASSISTANT.md`, architecture, security, and VM evidence current. Do not present a feature as working solely because tests pass.
