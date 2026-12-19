from typer.testing import CliRunner

from agenticfab import __version__
from agenticfab.main import app


def test_version() -> None:
    result = CliRunner().invoke(app, ["--version"])
    assert result.exit_code == 0
    assert result.output == f"afab {__version__}\n"
