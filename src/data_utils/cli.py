"""CLI interface for data_utils."""

import click

from data_utils import transform_csv, validate_json, clean_text


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """Data Utils Toolkit — CLI for common data processing tasks."""
    pass


@cli.command()
@click.argument("input_path", type=click.Path(exists=True))
@click.argument("output_path", type=click.Path())
def transform(input_path, output_path):
    """Transform CSV data from INPUT_PATH to OUTPUT_PATH."""
    success = transform_csv(input_path, output_path)
    if success:
        click.echo(f"Successfully transformed {input_path} -> {output_path}")
    else:
        click.echo("Transformation failed.")
        raise SystemExit(1)


@cli.command()
@click.argument("text")
def clean(text):
    """Clean TEXT by removing extra whitespace."""
    result = clean_text(text)
    click.echo(result)


if __name__ == "__main__":
    cli()
