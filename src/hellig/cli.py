"""hg — command line interface for Hellig."""

from __future__ import annotations

import click

from hellig import __version__
from hellig.agent import Agent
from hellig.orchestrator import Orchestrator
from hellig.program import Program


@click.group(help="Hellig — multi-agent natural language orchestration.")
@click.version_option(__version__, prog_name="hg")
def cli() -> None:
    pass


@cli.command()
def version() -> None:
    click.echo(f"hellig {__version__}")


@cli.command()
@click.argument("name", default="world")
def hello(name: str) -> None:
    click.echo(f"Hello, {name}! Welcome to Hellig.")


@cli.command()
@click.option("--agent", "agents", multiple=True, help="Agent name to register (repeatable).")
@click.option("--step", "steps", multiple=True, nargs=2, metavar="AGENT PROMPT",
              help="Step pairs: --step researcher 'Find X' (repeatable).")
def run(agents: tuple[str, ...], steps: tuple[tuple[str, str], ...]) -> None:
    """Run an ad-hoc program from the command line."""
    orchestrator = Orchestrator()
    for name in agents:
        orchestrator.register(Agent(name=name))
    program = Program(name="cli")
    for agent_name, prompt in steps:
        program.add(agent_name, prompt)
    if not program.steps:
        click.echo("No steps provided. Use --step AGENT PROMPT.")
        return
    for key, value in orchestrator.run(program).items():
        click.echo(f"{key}: {value}")


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
