# Getting started

## Install

=== "uv"

    ```bash
    uv add hellig
    ```

=== "pip"

    ```bash
    pip install hellig
    ```

=== "pipx (CLI only)"

    ```bash
    pipx install hellig
    ```

Verify the install:

```bash
hg version
# hellig 0.0.1
```

## Your first interactive session

Run `hg` with no arguments to open the REPL:

```text
$ hg
hellig 0.0.1 — natural language programming.
Type your request, or use directives:
  : text          say literal text
  ? question      ask the user (use '? q -> var' to name the variable)
  @agent prompt   call a named agent
  !tool k=v       invoke a tool
Commands: /help  /history  /scope  /reset  /exit

hg » ? What's your name? -> name
What's your name? › Hang
hg » : Hi {name}, welcome to Hellig!
Hi Hang, welcome to Hellig!
hg » /scope
name = 'Hang'
hg » /exit
```

Each line you type becomes one **turn**. Inside a turn the compiler emits a
small program; the runtime executes it, possibly asking you follow-up
questions. Scope persists across turns, so later turns can reference earlier
answers.

## One-shot runs

Pipe a multi-line program directly:

```bash
hg run --show-program '? What city are you in? -> city
: The forecast for {city}: sunny.'
```

`--show-program` prints the compiled instructions before running them — handy
when you want to see what the compiler did.

## Compile without executing

```bash
hg compile '? topic -> t
@writer draft an intro about {t} -> draft
: Draft ready ({{ len(draft) }} chars).'
```

This is the fastest way to understand the [stub compiler syntax](stub-compiler.md).

## Next steps

- Read [Concepts](concepts.md) to understand compiler / runtime / session.
- Browse the [Instruction set](instruction-set.md) reference.
- Learn how to [register agents and plug in an LLM compiler](extending.md).
