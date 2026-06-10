# Hellig

> A **natural language programming** framework powered by multi-agent orchestration.

Hellig treats natural language as a programming language. The `hg` command is its
**compiler + interpreter**: it turns what you type into an agent program — a small
sequence of instructions like *say*, *ask the user*, *call an agent*, *invoke a
tool* — and runs that program on the Hellig runtime. The runtime can pause to ask
follow-up questions, carry conversational state across turns, and dispatch work
to any agent you register. Think of it as a tiny, hackable agent OS for the
terminal in the spirit of Claude Code.

[![PyPI](https://img.shields.io/pypi/v/hellig.svg)](https://pypi.org/project/hellig/)
[![Python](https://img.shields.io/pypi/pyversions/hellig.svg)](https://pypi.org/project/hellig/)
[![Docs](https://img.shields.io/badge/docs-hspk.github.io%2Fhellig-blue)](https://hspk.github.io/hellig/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](#license)

## Install

```bash
pip install hellig          # or: uv add hellig
hg                          # start an interactive session
```

## Mental model

```
┌───────────────┐   compile    ┌──────────────┐   execute    ┌──────────────┐
│  natural lang │ ───────────▶ │   Program    │ ───────────▶ │   Runtime    │
│  (what you    │              │  (sequence   │              │ (agents +    │
│   typed)      │              │   of ops)    │              │  tools + IO) │
└───────────────┘              └──────────────┘              └──────┬───────┘
                                                                    │
                                                              asks ↕ user
```

* **Compiler** — turns NL into a `Program`. The default `StubCompiler` does
  offline line-based parsing; swap in an LLM-backed compiler for real NLP.
* **Runtime** — executes instructions, holds the scope, and routes calls to
  agents/tools. The runtime can **call back to the user** mid-program (`ask`).
* **Session** — wraps compiler + runtime for multi-turn conversations and keeps
  history so later turns build on earlier scope.

## The instruction set

The runtime understands a small core ISA. The compiler emits these from NL:

| Op    | Meaning                                                      |
| ----- | ------------------------------------------------------------ |
| `say`  | print a message to the user (supports `{var}` substitution)  |
| `ask`  | ask the user a question, bind the reply to a variable        |
| `call` | call a registered agent with a prompt, bind the result       |
| `tool` | invoke a registered tool function with kwargs                |
| `set`  | bind a literal value into scope                              |
| `done` | halt execution                                               |

## `hg` directives (built-in stub compiler)

Outside of an LLM-backed compiler, you can drive the runtime with a tiny
declarative syntax — one instruction per line:

```
? What city are you in? -> city     # ask
@weather forecast for {city} -> fc  # call agent 'weather'
: The forecast is {fc}.             # say
!echo text=hello -> greeting        # tool
```

Any line without a directive prefix is sent to the default agent.

## Interactive session

```text
$ hg
hellig 0.0.1 — natural language programming.
...
hg » ? What's your name? -> name
What's your name? › Hang
hg » : Hi {name}, welcome to Hellig!
Hi Hang, welcome to Hellig!
hg » /scope
name = 'Hang'
hg » /exit
```

REPL commands: `/help`, `/history`, `/scope`, `/reset`, `/compile <src>`, `/exit`.

## One-shot

```bash
hg run "? What's your name? -> name
: Hello {name}!" --show-program
```

`hg compile "..."` prints the compiled program without running it.

## Programmatic API

```python
from hellig import Agent, Runtime, Session, StubCompiler
from hellig.io import ScriptedIO

io = ScriptedIO(answers=["Hang"])
runtime = Runtime(io=io).register_agent(Agent(name="main"))
session = Session(compiler=StubCompiler(), runtime=runtime)

session.turn("? What's your name? -> name\n: Hello {name}!")
print(runtime.scope["name"])   # → 'Hang'
print(io.transcript)
```

## Plugging in an LLM compiler

`Compiler` is a Protocol — implement `compile(source, context) -> Program` and
return any sequence of `Instruction`s. Your LLM can emit the program as JSON,
which you decode into instructions; the runtime takes it from there.

```python
from hellig import Compiler, Instruction, Program

class MyLLMCompiler:
    def __init__(self, llm): self.llm = llm
    def compile(self, source, context=None):
        plan = self.llm.plan(source, context)   # returns list[dict]
        instrs = [Instruction(op=p["op"], args=p.get("args", {})) for p in plan]
        return Program(source=source, instructions=instrs)
```

## Development

```bash
uv sync
uv run hg --help
uv build

# Docs
uv sync --group docs
uv run mkdocs serve   # http://127.0.0.1:8000
```

## Documentation

Full docs live at **<https://hspk.github.io/hellig/>** — concepts, CLI
reference, the stub compiler grammar, instruction-set reference, the
programmatic Python API, and extension recipes (custom agents/tools, LLM
compilers, persistent sessions).

## Roadmap

* LLM-backed compiler reference implementation (OpenAI / Anthropic / local).
* Conditional and parallel instructions.
* Tool calling with typed schemas.
* Persistent session transcripts & replay.

## License

MIT © HSPK
