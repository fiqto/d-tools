"""Text converter interactive menu."""

import questionary
from rich.console import Console
from rich.panel import Panel

from .converter import (
    convert_to_uppercase,
    convert_to_lowercase,
    convert_to_title_case,
    convert_to_snake_case,
    convert_to_kebab_case,
    convert_to_camel_case,
    convert_to_pascal_case,
)

console = Console()

CONVERTERS = {
    "UPPERCASE": convert_to_uppercase,
    "lowercase": convert_to_lowercase,
    "Title Case": convert_to_title_case,
    "snake_case": convert_to_snake_case,
    "kebab-case": convert_to_kebab_case,
    "camelCase": convert_to_camel_case,
    "PascalCase": convert_to_pascal_case,
}


def text_converter_menu() -> None:
    """Run the text converter interactive menu."""
    console.print("\n[bold cyan]Text Converter Tool[/bold cyan]\n")

    # Get input text
    text = questionary.text(
        "Enter the text to convert:",
        validate=lambda x: len(x) > 0 or "Text cannot be empty"
    ).ask()

    if not text:
        console.print("[yellow]Operation cancelled.[/yellow]")
        return

    # Select conversion type
    conversion_type = questionary.select(
        "Select conversion type:",
        choices=list(CONVERTERS.keys()) + [questionary.Separator(), "Cancel"],
        style=questionary.Style([
            ('selected', 'fg:cyan bold'),
            ('pointer', 'fg:cyan bold'),
        ])
    ).ask()

    if not conversion_type or conversion_type == "Cancel":
        console.print("[yellow]Operation cancelled.[/yellow]")
        return

    # Perform conversion
    converter = CONVERTERS[conversion_type]
    result = converter(text)

    # Display result
    console.print()
    console.print(Panel(
        f"[bold]Original:[/bold] {text}\n[bold]Result:[/bold] {result}",
        title=f"Converted to {conversion_type}",
        border_style="green"
    ))

    # Ask if user wants to copy to clipboard (optional feature)
    copy_to_clipboard = questionary.confirm(
        "Copy result to clipboard? (requires pyperclip)",
        default=False
    ).ask()

    if copy_to_clipboard:
        try:
            import pyperclip
            pyperclip.copy(result)
            console.print("[green]✓ Copied to clipboard![/green]")
        except ImportError:
            console.print("[yellow]⚠ pyperclip not installed. Install with: pip install pyperclip[/yellow]")
        except Exception as e:
            console.print(f"[red]✗ Error copying to clipboard: {e}[/red]")
