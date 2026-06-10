"""IO adapters — how the runtime talks to the user."""

from __future__ import annotations

from typing import Protocol

import click


class IO(Protocol):
    def say(self, text: str) -> None: ...
    def ask(self, prompt: str) -> str: ...


class ClickIO:
    def say(self, text: str) -> None:
        click.echo(text)

    def ask(self, prompt: str) -> str:
        return click.prompt(prompt, prompt_suffix=" › ", type=str)


class ScriptedIO:
    """Deterministic IO for tests — replays a queue of answers."""

    def __init__(self, answers: list[str] | None = None) -> None:
        self.answers = list(answers or [])
        self.transcript: list[tuple[str, str]] = []

    def say(self, text: str) -> None:
        self.transcript.append(("say", text))

    def ask(self, prompt: str) -> str:
        if not self.answers:
            raise RuntimeError(f"No scripted answer for prompt: {prompt!r}")
        reply = self.answers.pop(0)
        self.transcript.append(("ask", prompt))
        self.transcript.append(("reply", reply))
        return reply
