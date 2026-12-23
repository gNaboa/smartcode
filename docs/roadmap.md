# Roadmap

One milestone at a time. Each one ends with tests, updated docs and, where speed matters, a
benchmark.

0. **Project scaffold** (done): Cargo workspace, Python package, PyO3/Maturin boundary with
   one smoke-test function, minimal CLI, tests, docs.
1. **Python reference indexer**: walk a repository and list source files in pure Python. A
   readable baseline to compare the Rust version against.
2. **Rust repository scanner**: the same job in `crates/indexer`, gitignore-aware and parallel,
   exposed through the bindings.
3. **AST parsing with Tree-sitter**: parse source files into syntax trees.
4. **Symbol extraction**: functions, classes, imports and references from the syntax trees.
5. **Code dependency graphs**: build the graph of symbols and references in `crates/graph`.
6. **Python–Rust integration expansion**: typed results across the boundary, error handling,
   releasing the GIL for long-running work.
7. **Neo4j persistence**: store the graph so it can be queried.
8. **Semantic retrieval and embeddings**: embed code for similarity search.
9. **MCP server**: expose the engine to AI coding agents as MCP tools.
10. **Hybrid graph and vector retrieval**: combine graph structure with semantic search.
11. **AI code review and impact analysis**: what a change affects, and low-quality code signals.
12. **Langfuse observability**: trace retrieval and LLM calls.
13. **Evaluations and performance benchmarks**: measure retrieval quality and speed.
14. **Open-source release**: packaging, CI, contributor docs.
