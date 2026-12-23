# AI Code Intelligence Engine

An open-source engine that analyzes software repositories, builds code knowledge graphs and
gives AI coding agents (Claude Code, Codex and others) structured, context-aware information
about a codebase through the Model Context Protocol (MCP).

> **Status:** project scaffold only. The build, the Python ↔ Rust boundary and a minimal CLI
> work. No indexing, parsing, graph or AI features exist yet. See [the roadmap](docs/roadmap.md).

## Long-term vision

AI coding agents often work on large codebases with too little context. This engine aims to help
them:

- understand large codebases and retrieve the context that matters
- follow dependencies between files and symbols
- estimate the impact of a change before it is made
- detect low-quality AI-generated code

It is also a learning project in AI and systems engineering: Rust/Python interoperability, static
analysis, ASTs, knowledge graphs, retrieval, MCP, observability and evaluations.

## Technology stack

| Layer | Now | Later |
| --- | --- | --- |
| Python (AI and orchestration) | Python 3.12+, uv, pytest, Ruff | Pydantic, FastAPI, MCP SDK, Sentence Transformers, LiteLLM, Langfuse |
| Rust (performance core) | stable Rust, Cargo workspace | Tree-sitter, Rayon, Petgraph, Serde, Ignore, Criterion |
| Interop | PyO3, Maturin | |
| Infrastructure | none | Neo4j, Docker Compose, GitHub Actions |

## Architecture

```
python/code_intelligence   Python application layer (CLI today)
        │  import code_intelligence._native
crates/bindings            PyO3 bindings, the only crate that knows about Python
        │
crates/indexer, graph      Rust core (placeholders today)
```

Python and Rust run in the same process. Rust is compiled into a native extension module that
Python imports directly. There is no HTTP between them. Details in
[docs/architecture.md](docs/architecture.md).

## Repository layout

```
crates/
  bindings/        PyO3 extension module → code_intelligence._native
  indexer/         repository scanning and parsing (placeholder)
  graph/           dependency graph (placeholder)
python/code_intelligence/
  __init__.py      package and version
  cli.py           `code-intelligence` command
  _native.pyi      type stubs for the extension
tests/             pytest tests, including the Rust boundary
docs/              architecture and roadmap
Cargo.toml         Cargo workspace
pyproject.toml     Python project, Maturin build, Ruff and pytest config
```

## Prerequisites

- [uv](https://docs.astral.sh/uv/) (installs Python 3.12+ if needed)
- [Rust](https://rustup.rs/) via rustup. `rust-toolchain.toml` selects the stable toolchain.
- A C toolchain for linking (`build-essential` on Linux). **On Windows**, develop inside WSL;
  native Windows builds also need the Microsoft C++ Build Tools.

## Installation

```sh
git clone https://github.com/gNaboa/smartcode.git
cd smartcode
uv sync
```

`uv sync` creates `.venv`, installs the dependencies and builds the Rust extension with Maturin.

## Build

```sh
cargo build --workspace                    # compile all Rust crates
uv run maturin develop --uv                # debug build of the extension (optional)
uv run maturin develop --uv --release      # optimized build of the extension
uv build                                   # build an sdist and a wheel into dist/
```

You rarely need `maturin develop`: `uv sync` and `uv run` rebuild the extension on their own when
Rust sources change. They make optimized (release) builds, while plain `maturin develop` makes an
unoptimized debug build. Always benchmark a release build. See
[debug and release builds](docs/architecture.md#debug-and-release-builds).

## Run

```sh
uv run code-intelligence
```

```
AI Code Intelligence Engine
Python application version: 0.1.0
Rust engine version:        0.1.0
```

## Test and lint

```sh
uv run pytest                                          # Python tests, including the Rust boundary
cargo test --workspace                                 # Rust tests
uv run ruff check . && uv run ruff format --check .    # Python lint and format
cargo fmt --all --check && cargo clippy --workspace --all-targets -- -D warnings
```

## Current status

Milestone 0, the project scaffold, is in place:

- Cargo workspace with `indexer`, `graph` (empty placeholders) and `bindings`
- one Rust function, `engine_version()`, callable from Python
- a CLI that prints the project name and both versions
- tests, linting and formatting configured

Next: milestone 1, a Python reference indexer. See [docs/roadmap.md](docs/roadmap.md).
