"""File organization functions."""

import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict, List

import questionary
from rich.console import Console
from rich.table import Table

console = Console()


def get_file_extension(file_path: Path) -> str:
    """Get file extension without the dot."""
    return file_path.suffix[1:].lower() if file_path.suffix else "no_extension"


def get_files_by_extension(directory: Path) -> Dict[str, List[Path]]:
    """Group files by their extension."""
    files_by_ext: Dict[str, List[Path]] = {}

    for item in directory.iterdir():
        if item.is_file():
            ext = get_file_extension(item)
            if ext not in files_by_ext:
                files_by_ext[ext] = []
            files_by_ext[ext].append(item)

    return files_by_ext


def get_files_by_date(directory: Path) -> Dict[str, List[Path]]:
    """Group files by their modification date (year-month)."""
    files_by_date: Dict[str, List[Path]] = {}

    for item in directory.iterdir():
        if item.is_file():
            mtime = datetime.fromtimestamp(item.stat().st_mtime)
            date_key = mtime.strftime("%Y-%m")
            if date_key not in files_by_date:
                files_by_date[date_key] = []
            files_by_date[date_key].append(item)

    return files_by_date


def organize_by_extension(directory: Path, dry_run: bool = False) -> None:
    """Organize files by their extension."""
    files_by_ext = get_files_by_extension(directory)

    if not files_by_ext:
        console.print("[yellow]No files found to organize.[/yellow]")
        return

    # Display preview
    table = Table(title="Files to Organize by Extension")
    table.add_column("Extension", style="cyan")
    table.add_column("Count", style="green")
    table.add_column("Destination Folder", style="yellow")

    for ext, files in sorted(files_by_ext.items()):
        folder_name = ext if ext != "no_extension" else "others"
        table.add_row(ext, str(len(files)), folder_name)

    console.print(table)

    if dry_run:
        console.print("\n[yellow]This is a dry run. No files will be moved.[/yellow]")
        return

    # Confirm action
    confirm = questionary.confirm(
        "Do you want to proceed with organizing these files?",
        default=False
    ).ask()

    if not confirm:
        console.print("[yellow]Operation cancelled.[/yellow]")
        return

    # Organize files
    moved_count = 0
    for ext, files in files_by_ext.items():
        folder_name = ext if ext != "no_extension" else "others"
        target_dir = directory / folder_name
        target_dir.mkdir(exist_ok=True)

        for file in files:
            try:
                shutil.move(str(file), str(target_dir / file.name))
                moved_count += 1
            except Exception as e:
                console.print(f"[red]✗ Error moving {file.name}: {e}[/red]")

    console.print(f"\n[green]✓ Successfully organized {moved_count} files![/green]")
