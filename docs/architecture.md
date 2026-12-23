# Architecture

## Two layers, one process

The engine is a single Python process that loads a native Rust library. There is no server
between them, no HTTP, no separate service.

```
┌──────────────────────────────────────────────┐
│ Python application layer (python/)           │
│   CLI · later: MCP tools, retrieval, LLMs    │
├──────────────── native boundary ─────────────┤
│ crates/bindings  →  code_intelligence._native│
├──────────────────────────────────────────────┤
│ Rust core: crates/indexer, crates/graph      │
└──────────────────────────────────────────────┘
```

### Rust core: `crates/indexer`, `crates/graph`

Plain Rust libraries with no knowledge of Python. They will own the work that must be fast,
parallel and deterministic:

- repository scanning and incremental indexing
- source parsing (Tree-sitter) and symbol extraction
- dependency graph construction and static analysis

Keeping them free of PyO3 means they can be tested, benchmarked and reused (for example by a
future Rust CLI) without a Python interpreter.

### Interoperability layer: `crates/bindings`

The only crate that depends on PyO3. It compiles to a shared library (`.pyd` on Windows, `.so`
elsewhere) that Python imports as `code_intelligence._native`. Its job is translation: take
Python arguments, call the core crates, and return Python objects. It should contain no
analysis logic of its own.

Today it exposes one function, `engine_version()`, as a smoke test of the boundary.

### Python application layer: `python/code_intelligence`

Everything that benefits from Python's ecosystem: AI orchestration, embeddings and semantic
retrieval, LLM integrations, MCP tools, observability, evaluations and user-facing interfaces.
Pydantic will validate the data that crosses into this layer.

## Why PyO3 and Maturin

- **In-process calls.** A native extension call costs about as much as a normal Python function
  call. An HTTP or IPC hop would add serialization and latency to every request and a second
  process to deploy and monitor.
- **PyO3** generates the C-API glue (reference counting, the GIL, type conversion), so the
  bindings stay safe Rust.
- **Maturin** is the build backend in `pyproject.toml`. It compiles the Rust crate with Cargo and
  packages the result together with the pure-Python sources into one wheel, so `uv sync` and
  `pip install` work like any other Python package.
- **abi3 (stable ABI), Python 3.12+.** One compiled wheel works on every Python version from 3.12
  up, instead of one wheel per version.

### Layout choices

- `pyproject.toml` sits at the repository root and points Maturin at
  `crates/bindings/Cargo.toml`, so the Cargo workspace and the Python project share one root.
- Python sources live under `python/` (Maturin's `python-source`). That keeps the importable
  package out of the root, so it can only be imported once it is installed, not by accident
  because of the current directory. In development the install is *editable*: a `.pth` file in
  `.venv` points at `python/`, so tests do import the source tree, and the compiled extension is
  written there too. To test what users get, install the built wheel in a clean environment.
- The bindings crate's library is named `_native` because Python looks for an initializer
  called `PyInit__native` when importing `code_intelligence._native`.
- The bindings crate is tested from Python (`tests/test_bindings.py`), across the real boundary,
  rather than with `cargo test`, which would need a Python interpreter linked into the test
  binary.

### Debug and release builds

Cargo compiles with a *profile*, and the profile changes how fast the extension runs:

| Profile | Built by | Characteristics |
| --- | --- | --- |
| debug (`dev`) | `cargo build`, `cargo test`, `maturin develop` | no optimization, debug info, integer overflow checks |
| release | `uv sync`, `uv run`, `uv build`, `maturin develop --release` | optimized using `[profile.release]` in `Cargo.toml` |

`uv run` rebuilds only when a file listed in `[tool.uv].cache-keys` changes. After a plain
`maturin develop`, the debug extension therefore stays in place until the next rebuild. Before
benchmarking, always run `uv run maturin develop --uv --release`.

## Future data flow

Planned, not implemented. See `roadmap.md`.

```
repository on disk
  → [Rust] scan files (respect .gitignore), detect changes
  → [Rust] parse with Tree-sitter, extract symbols and references
  → [Rust] build dependency graph
  → [bindings] hand results to Python as typed objects
  → [Python] validate (Pydantic), persist graph (Neo4j), compute embeddings
  → [Python] hybrid graph + vector retrieval
  → [Python] serve context to AI agents through MCP tools
```
