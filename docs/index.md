---
hide:
  - navigation
---

# Hellig

> A **natural language programming** framework powered by multi-agent orchestration.

Hellig treats natural language as a programming language. The `hg` command is
its **compiler + interpreter**: it turns what you type into an agent program — a
small sequence of instructions like *say*, *ask the user*, *call an agent*,
*invoke a tool* — and runs that program on the Hellig runtime. The runtime can
pause to ask follow-up questions, carry conversational state across turns, and
dispatch work to any agent you register. Think of it as a tiny, hackable agent
OS for the terminal in the spirit of Claude Code.

[Get started](getting-started.md){ .md-button .md-button--primary }
[Concepts](concepts.md){ .md-button }
[GitHub](https://github.com/HSPK/hellig){ .md-button }

## The big picture

```text
┌───────────────┐   compile    ┌──────────────┐   execute    ┌──────────────┐
│  natural lang │ ───────────▶ │   Program    │ ───────────▶ │   Runtime    │
│  (what you    │              │  (sequence   │              │ (agents +    │
│   typed)      │              │   of ops)    │              │  tools + IO) │
└───────────────┘              └──────────────┘              └──────┬───────┘
                                                                    │
                                                              asks ↕ user
```

## Highlights

<div class="grid cards" markdown>

-   :material-language-python:{ .lg .middle } __Pythonic core__

    ---

    A handful of small dataclasses — `Agent`, `Instruction`, `Program`,
    `Runtime`, `Session` — nothing magical, nothing hidden.

-   :material-keyboard:{ .lg .middle } __`hg` CLI__

    ---

    An interactive REPL plus one-shot `hg run` and `hg compile`. Built with
    [Click](https://click.palletsprojects.com/).

-   :material-account-question:{ .lg .middle } __Asks back__

    ---

    The `ask` instruction pauses execution and prompts the user mid-program.
    Pluggable `IO` adapters cover terminals, tests, and custom UIs.

-   :material-puzzle:{ .lg .middle } __Plug your own compiler__

    ---

    Ship the default offline `StubCompiler` or implement `Compiler.compile`
    with any LLM to translate richer prompts.

</div>

## A 30-second taste

```bash
pip install hellig
hg
```

```text
hellig 0.0.1 — natural language programming.
hg » ? What city are you in? -> city
What city are you in? › Beijing
hg » : The weather in {city} looks great today.
The weather in Beijing looks great today.
hg » /scope
city = 'Beijing'
```

Continue with [Getting started](getting-started.md).
