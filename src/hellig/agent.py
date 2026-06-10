"""Agent abstractions for Hellig."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Protocol


class AgentRuntime(Protocol):
    def __call__(self, prompt: str, **context: Any) -> str: ...


@dataclass
class Agent:
    name: str
    instructions: str = ""
    runtime: AgentRuntime | None = None
    tools: dict[str, Callable[..., Any]] = field(default_factory=dict)

    def run(self, prompt: str, **context: Any) -> str:
        if self.runtime is None:
            return f"[{self.name}] {prompt}"
        return self.runtime(self._compose(prompt), **context)

    def tool(self, func: Callable[..., Any]) -> Callable[..., Any]:
        self.tools[func.__name__] = func
        return func

    def _compose(self, prompt: str) -> str:
        if not self.instructions:
            return prompt
        return f"{self.instructions}\n\n{prompt}"
