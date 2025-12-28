"""Main CLI entry point with wizard interface."""

import sys
from typing import Optional

import click
import questionary
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from tools.text_converter import text_converter_menu
from tools.file_organizer import file_organizer_menu

__version__ = "0.1.0"

console = Console()


def display_banner() -> None:
    """Display the application banner."""
    banner = Text("D-Tools", style="bold cyan", justify="center")
    subtitle = Text("CLI Wizard - Your Collection of Useful Tools", style="italic", justify="center")

    console.print()
    console.print(Panel(
        f"{banner}\n{subtitle}\n\nVersion: {__version__}",
        border_style="cyan",
        padding=(1, 2)
    ))
    console.print()


def get_menu_choice() -> Optional[str]:
    """Display menu and get user choice."""
    choices = [
        "Text Converter - Convert text between different formats",
        "File Organizer - Organize files by extension or date",
        questionary.Separator(),
        "Exit"
    ]

    choice = questionary.select(
        "What would you like to do?",
        choices=choices,
        style=questionary.Style([
            ('selected', 'fg:cyan bold'),
            ('pointer', 'fg:cyan bold'),
            ('highlighted', 'fg:cyan'),
        ])
    ).ask()

    return choice


def run_wizard() -> None:
    """Run the interactive wizard."""
    display_banner()

    while True:
        choice = get_menu_choice()

        if choice is None or choice == "Exit":
            console.print("\n[cyan]Thank you for using D-Tools! Goodbye! 👋[/cyan]\n")
            sys.exit(0)

        # Route to appropriate tool
        if choice.startswith("Text Converter"):
            text_converter_menu()
        elif choice.startswith("File Organizer"):
            file_organizer_menu()

        console.print()


@click.group(invoke_without_command=True)
@click.option('--version', is_flag=True, help='Show version and exit')
@click.pass_context
def cli(ctx: click.Context, version: bool) -> None:
    """D-Tools - A collection of useful CLI tools with wizard interface.

    Run without arguments to start the interactive wizard.
    """
    if version:
        console.print(f"D-Tools version {__version__}")
        sys.exit(0)

    if ctx.invoked_subcommand is None:
        # No subcommand provided, run wizard
        run_wizard()


@cli.command()
def wizard() -> None:
    """Start the interactive wizard."""
    run_wizard()


@cli.command()
def text_converter() -> None:
    """Text conversion tools."""
    text_converter_menu()


@cli.command()
def file_organizer() -> None:
    """File organization tools."""
    file_organizer_menu()


if __name__ == "__main__":
    cli()
