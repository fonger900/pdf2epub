import click
import os
from rich.console import Console
from rich.progress import Progress
from pdf2epub.converter import PDFToEPUBConverter

console = Console()

@click.command()
@click.argument('input_pdf', type=click.Path(exists=True))
@click.option('-o', '--output', type=click.Path(), help="Output path for the EPUB file")
@click.option('-t', '--title', help="Title of the book")
@click.option('-a', '--author', help="Author of the book")
@click.option('--dpi', type=int, default=96, help="DPI for extracted images (default: 96)")
@click.option('--image-format', type=click.Choice(['png', 'jpg', 'webp']), default='jpg', help="Format for extracted images (default: jpg)")
@click.option('--toc-depth', type=int, default=2, help="Depth of Table of Contents (default: 2)")
def main(input_pdf, output, title, author, dpi, image_format, toc_depth):
    """Convert PDF to EPUB."""
    try:
        if not output:
            output = os.path.splitext(input_pdf)[0] + ".epub"

        console.print(f"[bold blue]Starting conversion of [green]{input_pdf}[/green]...[/bold blue]")

        converter = PDFToEPUBConverter(input_pdf, output, title, author, dpi, image_format, toc_depth)

        with Progress() as progress:
            task = progress.add_task("[cyan]Converting PDF...", total=100)
            
            def progress_callback(current, total, description=None):
                if description:
                    progress.update(task, completed=current, description=f"[cyan]{description}")
                else:
                    progress.update(task, completed=current)

            converter.convert(progress_callback=progress_callback)

        console.print(f"[bold green]Successfully converted [cyan]{input_pdf}[/cyan] to [cyan]{output}[/cyan]![/bold green]")

    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {str(e)}")
        raise click.Abort()

if __name__ == "__main__":
    main()
