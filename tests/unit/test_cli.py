
"""Tests for the CLI interface."""

from typer.testing import CliRunner

from uwa import __version__
from uwa.cli import app

runner = CliRunner()


def test_version_command():
    result = runner.invoke(app, ["version"])

    assert result.exit_code == 0
    assert __version__ in result.output


def test_info_command():
    result = runner.invoke(app, ["info"])

    assert result.exit_code == 0
    assert "ULTIMATE WiFi Auditor" in result.output


def test_status_command():
    result = runner.invoke(app, ["status"])

    assert result.exit_code == 0
    assert "initialized successfully" in result.output
