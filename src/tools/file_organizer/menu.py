"""File organizer interactive menu."""

from pathlib import Path

import questionary
from rich.console import Console

from .organizer import organize_by_extension

console = Console()


def file_organizer_menu() -> None:
    """Run the file organizer interactive menu."""
    console.print("\n[bold cyan]File Organizer Tool[/bold cyan]\n")

    # Get directory path
    directory_path = questionary.path(
        "Enter the directory path to organize:",
        only_directories=True
    ).ask()

    if not directory_path:
        console.print("[yellow]Operation cancelled.[/yellow]")
        return

    directory = Path(directory_path)

    if not directory.exists() or not directory.is_dir():
        console.print("[red]✗ Invalid directory path.[/red]")
        return

    # Select organization method
    method = questionary.select(
        "How would you like to organize files?",
        choices=[
            "By Extension (group by file type)",
            "By Date (group by modification date)",
            questionary.Separator(),
            "Cancel"
        ],
        style=questionary.Style([
            ('selected', 'fg:cyan bold'),
            ('pointer', 'fg:cyan bold'),
        ])
    ).ask()

    if not method or method == "Cancel":
        console.print("[yellow]Operation cancelled.[/yellow]")
        return

    # Dry run option
    dry_run = questionary.confirm(
        "Preview changes without moving files? (dry run)",
        default=True
    ).ask()

    # Organize based on selected method
    if method.startswith("By Extension"):
        organize_by_extension(directory, dry_run)
    elif method.startswith("By Date"):
        console.print("[yellow]Date-based organization coming soon![/yellow]")
