//! Python bindings for the Rust core.
//!
//! This crate is the only place that knows about Python. The core crates
//! (`indexer`, `graph`) stay plain Rust, and this layer translates between
//! Rust types and Python objects.

use pyo3::prelude::*;

/// Return the version of the native Rust engine.
///
/// The value is the workspace version from the root `Cargo.toml`, baked in at
/// compile time.
#[pyfunction]
fn engine_version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

/// The `code_intelligence._native` extension module.
#[pymodule]
fn _native(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(engine_version, m)?)?;
    Ok(())
}
