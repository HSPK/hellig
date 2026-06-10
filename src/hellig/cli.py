"""hg — compile natural language and run it on the Hellig runtime."""

from __future__ import annotations

import click

from hellig import __version__
from hellig.agent import Agent
from hellig.compiler import StubCompiler
from hellig.io import ClickIO
from hellig.runtime import Runtime
from hellig.session import Session

BANNER = f"""hellig {__version__} — natural language programming.
Type your request, or use directives:
  : text          say literal text
  ? question      ask the user (use '? q -> var' to name the variable)
  @agent prompt   call a named agent
  !tool k=v       invoke a tool
Commands: /help  /history  /scope  /reset  /exit
"""


def _default_session() -> Session:
    runtime = Runtime(io=ClickIO())
    runtime.register_agent(Agent(name="main", instructions="You are the default Hellig agent."))
    runtime.register_tool("echo", lambda text="": text)
    return Session(compiler=StubCompiler(default_agent="main"), runtime=runtime)


@click.group(invoke_without_command=True, help="Hellig — natural language programming.")
@click.version_option(__version__, prog_name="hg")
@click.pass_context
def cli(ctx: click.Context) -> None:
    if ctx.invoked_subcommand is None:
        ctx.invoke(repl)


@cli.command()
def version() -> None:
    click.echo(f"hellig {__version__}")


@cli.command()
@click.argument("source", nargs=-1, required=True)
@click.option("--show-program/--no-show-program", default=False, help="Print the compiled program first.")
def run(source: tuple[str, ...], show_program: bool) -> None:
    """Compile SOURCE and run a single turn."""
    text = " ".join(source)
    session = _default_session()
    if show_program:
        program = session.compiler.compile(text)
        click.echo(click.style("# program", fg="cyan"))
        click.echo(program.to_text())
        click.echo(click.style("# output", fg="cyan"))
    session.turn(text)


@cli.command()
@click.argument("source", nargs=-1, required=True)
def compile(source: tuple[str, ...]) -> None:
    """Compile SOURCE and print the program without running it."""
    text = " ".join(source)
    program = StubCompiler().compile(text)
    click.echo(program.to_text())


@cli.command()
def repl() -> None:
    """Start an interactive Hellig session (default if no subcommand)."""
    session = _default_session()
    click.echo(BANNER)
    while True:
        try:
            raw = click.prompt("hg", prompt_suffix=" » ", default="", show_default=False)
        except (click.exceptions.Abort, EOFError):
            click.echo()
            break

        line = raw.strip()
        if not line:
            continue
        if line in {"/exit", "/quit", "/q"}:
            break
        if line == "/help":
            click.echo(BANNER)
            continue
        if line == "/history":
            for i, t in enumerate(session.history, 1):
                click.echo(f"{i}. {t.user}")
            continue
        if line == "/scope":
            for k, v in session.runtime.scope.items():
                click.echo(f"{k} = {v!r}")
            continue
        if line == "/reset":
            session.reset()
            click.echo("(session cleared)")
            continue
        if line.startswith("/compile "):
            program = session.compiler.compile(line[len("/compile "):])
            click.echo(program.to_text())
            continue

        try:
            session.turn(line)
        except Exception as exc:  # noqa: BLE001
            click.echo(click.style(f"error: {exc}", fg="red"))


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
