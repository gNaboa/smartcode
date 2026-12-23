"""Smoke tests for the Python package and the Rust extension boundary."""

import re

SEMVER = re.compile(r"^\d+\.\d+\.\d+")


def test_python_package_imports() -> None:
    import code_intelligence

    assert SEMVER.match(code_intelligence.__version__)


def test_native_extension_imports() -> None:
    from code_intelligence import _native

    assert callable(_native.engine_version)


def test_engine_version_is_callable_from_python() -> None:
    from code_intelligence._native import engine_version

    version = engine_version()

    assert isinstance(version, str)
    assert SEMVER.match(version)
