"""Runtime — executes a Program of Instructions.

The runtime owns the conversational scope: variables bound by ``ask``,
``call``, ``tool``, and ``set`` are available to later instructions via
``{name}`` substitution.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from hellig.agent import Agent
from hellig.instructions import Instruction, Program
from hellig.io import IO, ClickIO


class HaltError(Exception):
    """Raised to stop program execution early."""


@dataclass
class Runtime:
    io: IO = field(default_factory=ClickIO)
    agents: dict[str, Agent] = field(default_factory=dict)
    tools: dict[str, Callable[..., Any]] = field(default_factory=dict)
    scope: dict[str, Any] = field(default_factory=dict)

    def register_agent(self, agent: Agent) -> "Runtime":
        self.agents[agent.name] = agent
        return self

    def register_tool(self, name: str, func: Callable[..., Any]) -> "Runtime":
        self.tools[name] = func
        return self

    def execute(self, program: Program) -> dict[str, Any]:
        for instr in program:
            handler = getattr(self, f"_op_{instr.op}", None)
            if handler is None:
                raise ValueError(f"Unknown op: {instr.op}")
            try:
                handler(**instr.args)
            except HaltError:
                break
        return dict(self.scope)

    def _render(self, text: str) -> str:
        try:
            return text.format(**self.scope)
        except (KeyError, IndexError):
            return text

    def _bind(self, var: str | None, value: Any) -> None:
        if var:
            self.scope[var] = value

    def _op_say(self, text: str) -> None:
        self.io.say(self._render(text))

    def _op_ask(self, prompt: str, var: str) -> None:
        reply = self.io.ask(self._render(prompt))
        self.scope[var] = reply

    def _op_call(self, agent: str, prompt: str, var: str | None) -> None:
        a = self.agents.get(agent)
        if a is None:
            raise KeyError(f"Agent '{agent}' is not registered")
        result = a.respond(self._render(prompt), **self.scope)
        self._bind(var, result)

    def _op_tool(self, name: str, var: str | None, kwargs: dict[str, Any]) -> None:
        fn = self.tools.get(name)
        if fn is None:
            raise KeyError(f"Tool '{name}' is not registered")
        rendered = {k: self._render(str(v)) for k, v in kwargs.items()}
        self._bind(var, fn(**rendered))

    def _op_set(self, var: str, value: Any) -> None:
        self.scope[var] = self._render(value) if isinstance(value, str) else value

    def _op_done(self) -> None:
        raise HaltError
