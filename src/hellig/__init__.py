"""Hellig — natural language programming framework.

`hg` compiles natural language into an agent program and runs it on the
Hellig runtime. The runtime can call agents, invoke tools, ask the user
follow-up questions, and chain multi-turn conversations.
"""

from hellig.agent import Agent
from hellig.compiler import Compiler, StubCompiler
from hellig.instructions import Instruction, Program
from hellig.io import ClickIO, IO
from hellig.runtime import Runtime
from hellig.session import Session, Turn

__version__ = "0.0.1"

__all__ = [
    "Agent",
    "Compiler",
    "StubCompiler",
    "Instruction",
    "Program",
    "IO",
    "ClickIO",
    "Runtime",
    "Session",
    "Turn",
    "__version__",
]
