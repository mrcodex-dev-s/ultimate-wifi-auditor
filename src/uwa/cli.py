
"""Command-line interface for ULTIMATE WiFi Auditor."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from uwa import __app_name__, __version__

app = typer.Typer(
    name="uwa",
    help="ULTIMATE WiFi Auditor - Wi-Fi Security Auditing Framework",
    no_args_is_help=True,
    add_completion=False,
)

console = Console()


@app.command()
def version():
    """Display application version."""
    console.print(f"{__app_name__} v{__version__}")


@app.command()
def info():
    """Display application information."""

    table = Table(title="Application Information")

    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Name", __app_name__)
    table.add_row("Version", __version__)
    table.add_row("Status", "Under Development")
    table.add_row("Interface", "CLI")
    table.add_row("Testing Scope", "Authorized Networks Only")

    console.print(table)


@app.command()
def status():
    """Display application status."""

    console.print(
        Panel(
            "[bold green]Application initialized[/bold green]\n"
            "Core engine: Pending\n"
            "API: Pending\n"
            "Dashboard: Pending",
            title="ULTIMATE WiFi Auditor",
            border_style="blue",
        )
    )


if __name__ == "__main__":
    app()
