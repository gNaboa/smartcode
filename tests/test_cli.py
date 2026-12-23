import pytest

from code_intelligence import __version__, _native, cli


def test_cli_prints_name_and_both_versions(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    # Both real versions can be equal, which would hide a mix-up between the two lines.
    # A fake engine version that differs from the Python one makes a mix-up fail.
    monkeypatch.setattr(cli, "engine_version", lambda: "9.9.9-fake")

    cli.main()

    assert capsys.readouterr().out.splitlines() == [
        cli.PROJECT_NAME,
        f"Python application version: {__version__}",
        "Rust engine version:        9.9.9-fake",
    ]


def test_cli_uses_the_native_engine_version() -> None:
    assert cli.engine_version is _native.engine_version
