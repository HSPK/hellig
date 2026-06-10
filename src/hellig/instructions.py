"""Instruction set executed by the Hellig runtime."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

OpName = Literal["say", "ask", "call", "tool", "set", "done"]


@dataclass
class Instruction:
    op: OpName
    args: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def say(cls, text: str) -> "Instruction":
        return cls("say", {"text": text})

    @classmethod
    def ask(cls, prompt: str, var: str) -> "Instruction":
        return cls("ask", {"prompt": prompt, "var": var})

    @classmethod
    def call(cls, agent: str, prompt: str, var: str | None = None) -> "Instruction":
        return cls("call", {"agent": agent, "prompt": prompt, "var": var})

    @classmethod
    def tool(cls, name: str, var: str | None = None, **kwargs: Any) -> "Instruction":
        return cls("tool", {"name": name, "var": var, "kwargs": kwargs})

    @classmethod
    def set(cls, var: str, value: Any) -> "Instruction":
        return cls("set", {"var": var, "value": value})

    @classmethod
    def done(cls) -> "Instruction":
        return cls("done", {})


@dataclass
class Program:
    source: str
    instructions: list[Instruction] = field(default_factory=list)

    def __iter__(self):
        return iter(self.instructions)

    def __len__(self) -> int:
        return len(self.instructions)

    def to_text(self) -> str:
        lines = []
        for i in self.instructions:
            lines.append(f"{i.op}({', '.join(f'{k}={v!r}' for k, v in i.args.items())})")
        return "\n".join(lines)
