# CLAUDE.md

AI Code Intelligence Engine: a Rust core (crates/) exposed to a Python application layer
(python/code_intelligence) through PyO3 + Maturin. See docs/architecture.md and docs/roadmap.md.

## Working rules

- This is a learning-oriented engineering project. Explain important technical concepts and
  architectural decisions as you go.
- Implement features incrementally, one roadmap milestone at a time. Do not implement future
  milestones without explicit approval.
- Never silently expand the scope of a task.
- Prefer simple, maintainable implementations over premature abstractions.
- Keep Python and Rust responsibilities clearly separated: Rust does scanning, parsing, analysis
  and graph work; Python does orchestration, AI, retrieval, MCP and interfaces. They talk only
  through the native extension (`code_intelligence._native`), never over HTTP.
- Only `crates/bindings` may depend on PyO3. Core crates stay plain Rust.
- Prefer deterministic static analysis over LLM-generated assumptions.
- Do not introduce new dependencies without justification.
- Do not introduce frontend frameworks, databases or cloud services prematurely.
- Write tests for new functionality.
- Benchmark before claiming a performance improvement.
- Maintain a Python reference implementation when it helps to compare with Rust.
- Keep README.md and docs/ in sync with architectural changes.

## Commands

The toolchain (Rust, Cargo, uv, Python 3.12) lives in **WSL (Ubuntu-24.04)**, not on Windows.
From a Windows shell, run commands as
`wsl.exe -d Ubuntu-24.04 -e bash -lc 'cd /mnt/d/smartcode && <command>'`
(the default WSL distro is docker-desktop, so always pass `-d Ubuntu-24.04`).

```sh
uv sync                              # create .venv, install deps, build the extension (release)
uv run <command>                     # also rebuilds the extension (release) if Rust changed
uv run maturin develop --uv          # optional debug build; add --release before benchmarking
uv run pytest                        # Python tests (includes the Rust boundary)
cargo test --workspace               # Rust tests
cargo clippy --workspace --all-targets -- -D warnings
cargo fmt --all
uv run ruff check . && uv run ruff format --check .
uv run code-intelligence             # CLI
```
