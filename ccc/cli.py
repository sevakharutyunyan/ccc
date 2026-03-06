import os
import click

from ccc.strategies import ReActStrategy


@click.command()
def main() -> None:
    """CCC — agentic coding assistant REPL."""
    _repl()


def _repl() -> None:
    click.echo(f"CCC  [model: {os.getenv("CCC_MODEL", "openai/gpt-4o")}]  — type 'exit' to quit\n")

    while True:
        try:
            task = click.prompt(">", prompt_suffix=" ")
        except (EOFError, KeyboardInterrupt):
            click.echo("\nBye!")
            break

        if task.strip().lower() in {"exit", "quit"}:
            click.echo("Bye!")
            break

        result = ReActStrategy().run(task)
        click.echo(f"\n{result}\n")
