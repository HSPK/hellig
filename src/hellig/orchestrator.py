"""Orchestrator — executes a Program by routing steps to registered agents."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from hellig.agent import Agent
from hellig.program import Program


@dataclass
class Orchestrator:
    agents: dict[str, Agent] = field(default_factory=dict)

    def register(self, agent: Agent) -> "Orchestrator":
        self.agents[agent.name] = agent
        return self

    def run(self, program: Program, **context: Any) -> dict[str, str]:
        results: dict[str, str] = {}
        scope: dict[str, Any] = dict(context)
        for index, s in enumerate(program.steps):
            agent = self.agents.get(s.agent)
            if agent is None:
                raise KeyError(f"Agent '{s.agent}' is not registered")
            prompt = s.prompt.format(**scope) if scope else s.prompt
            result = agent.run(prompt, **scope)
            key = s.output or f"step_{index}"
            results[key] = result
            scope[key] = result
        return results
