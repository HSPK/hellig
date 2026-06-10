"""Compiler — translates natural language into a Program.

`Compiler` is a Protocol. The default `StubCompiler` does simple line-based
parsing so the framework runs without an external LLM. Plug in your own
compiler (backed by any LLM) by implementing `compile`.
"""

from __future__ import annotations

import re
from typing import Any, Protocol

from hellig.instructions import Instruction, Program


class Compiler(Protocol):
    def compile(self, source: str, context: dict[str, Any] | None = None) -> Program: ...


_ASK_RE = re.compile(r"^\?\s*(?P<q>.+?)(?:\s*->\s*(?P<var>\w+))?\s*$")
_SAY_RE = re.compile(r"^:\s*(?P<text>.+)$")
_CALL_RE = re.compile(r"^@(?P<agent>\w+)\s+(?P<prompt>.+?)(?:\s*->\s*(?P<var>\w+))?\s*$")
_TOOL_RE = re.compile(r"^!(?P<name>\w+)(?:\s+(?P<rest>.+?))?(?:\s*->\s*(?P<var>\w+))?\s*$")


class StubCompiler:
    """Line-based natural language → Program compiler.

    Each non-empty line becomes one instruction:

    * ``? question -> var``   ask the user, bind reply to ``var`` (default ``answer``)
    * ``: literal text``      say the (templated) text to the user
    * ``@agent prompt -> var`` call ``agent`` with prompt, bind result to ``var``
    * ``!tool key=val -> var`` invoke a registered tool with kwargs
    * any other line          call the default agent with the line as prompt

    Use ``{var}`` placeholders inside prompts/text — they are filled from
    runtime scope at execution time.
    """

    def __init__(self, default_agent: str = "main") -> None:
        self.default_agent = default_agent

    def compile(self, source: str, context: dict[str, Any] | None = None) -> Program:
        program = Program(source=source)
        anon = 0
        for raw in source.splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue

            if m := _ASK_RE.match(line):
                program.instructions.append(
                    Instruction.ask(prompt=m["q"], var=m["var"] or "answer")
                )
                continue

            if m := _SAY_RE.match(line):
                program.instructions.append(Instruction.say(m["text"]))
                continue

            if m := _CALL_RE.match(line):
                program.instructions.append(
                    Instruction.call(agent=m["agent"], prompt=m["prompt"], var=m["var"])
                )
                continue

            if m := _TOOL_RE.match(line):
                kwargs = _parse_kwargs(m["rest"] or "")
                program.instructions.append(
                    Instruction.tool(name=m["name"], var=m["var"], **kwargs)
                )
                continue

            var = f"r{anon}"
            anon += 1
            program.instructions.append(
                Instruction.call(agent=self.default_agent, prompt=line, var=var)
            )
            program.instructions.append(Instruction.say(f"{{{var}}}"))

        program.instructions.append(Instruction.done())
        return program


def _parse_kwargs(text: str) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for token in text.split():
        if "=" in token:
            k, v = token.split("=", 1)
            out[k] = v
    return out
