"""Session — multi-turn conversation glue between compiler, runtime, and user."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from hellig.compiler import Compiler, StubCompiler
from hellig.instructions import Program
from hellig.runtime import Runtime


@dataclass
class Turn:
    user: str
    program: Program
    scope: dict[str, Any] = field(default_factory=dict)


@dataclass
class Session:
    compiler: Compiler = field(default_factory=StubCompiler)
    runtime: Runtime = field(default_factory=Runtime)
    history: list[Turn] = field(default_factory=list)

    def turn(self, user_input: str) -> Turn:
        context = {"history": [t.user for t in self.history], "scope": dict(self.runtime.scope)}
        program = self.compiler.compile(user_input, context)
        scope_after = self.runtime.execute(program)
        turn = Turn(user=user_input, program=program, scope=scope_after)
        self.history.append(turn)
        return turn

    def reset(self) -> None:
        self.history.clear()
        self.runtime.scope.clear()
