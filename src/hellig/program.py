"""Program — natural language orchestration unit composed of steps."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class Step:
    agent: str
    prompt: str
    output: str | None = None


@dataclass
class Program:
    name: str
    steps: list[Step] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def add(self, agent: str, prompt: str, output: str | None = None) -> "Program":
        self.steps.append(Step(agent=agent, prompt=prompt, output=output))
        return self


def step(agent: str, prompt: str, output: str | None = None) -> Step:
    return Step(agent=agent, prompt=prompt, output=output)


ProgramFactory = Callable[..., Program]
