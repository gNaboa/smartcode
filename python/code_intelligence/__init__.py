"""AI Code Intelligence Engine.

The Python application layer. Performance-critical work lives in the Rust
extension module `code_intelligence._native`.
"""

from importlib.metadata import version

__version__ = version("code-intelligence")

__all__ = ["__version__"]
