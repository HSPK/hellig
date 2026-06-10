"""Agent — a named worker addressable by the runtime."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Protocol


class AgentRuntime(Protocol):
    def __call__(self, prompt: str, **context: Any) -> str: ...


def _echo(prompt: str, **_: Any) -> str:
    return prompt


@dataclass
class Agent:
    name: str
    instructions: str = ""
    runtime: AgentRuntime = field(default=_echo)

    def respond(self, prompt: str, **context: Any) -> str:
        if self.instructions:
            prompt = f"{self.instructions}\n\n{prompt}"
        return self.runtime(prompt, **context)
