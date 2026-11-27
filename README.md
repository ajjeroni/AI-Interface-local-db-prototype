# Local AI Platform

A research project in collaboration with Professor Abdoli exploring locally hosted AI systems for educational environments.

## Objective

Develop a proof of concept that allows users to interact with a locally hosted LLM through a web interface while storing conversation data in a local database, without relying on external cloud services.

## Technology Stack

| Technology | Purpose |
|---|---|
| Svelte | Lightweight frontend interface |
| FastAPI | Python backend and REST API |
| SQLite | Local conversation storage |
| Ollama | Local LLM inference |

## Prototype Features

- Create, view and resume conversations.
- Support stateful, multi-turn interactions.
- Provide entire conversation history as context, within model limits.
- Generate non-streaming AI responses.
- Store messages and timestamps locally.
- Operate offline after initial setup.
- Support single-user operation.

## Future Development

- Retrieval-Augmented Generation (RAG).
- Captive portal integration.
- Multi-user support and authentication.
- Streaming responses.
- Performance benchmarking and scalability.
- Educational research data collection, subject to appropriate approvals.

## Development Environment

- Apple M5 Pro
- 24 GB unified memory

## Project Status

- [x] Technology research and selection
- [x] Prototype requirements definition
- [ ] System design
- [ ] LLM selection
- [ ] Implementation
- [ ] Testing and validation

The project is currently in its initial proof-of-concept stage. Technology choices are subject to change as research requirements evolve.