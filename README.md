# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python.

## Run and validate

```bash
uv run sloperator.py examples/fib.slop       # run a program
uv run sloperator.py --check examples/fib.slop  # check syntax without executing
uv run pytest                               # tests
uv run ruff format --check                  # formatting
uv run ruff check                           # linting
uv run ty check                             # type checking
```

`--check` exits with `0` on success, `1` for lexical or syntax errors, and `2`
for command-line or file-read errors. It does not detect runtime errors.

## Language

SlopLang programs use the `.slop` extension. See the
[language specification](docs/spec.md) for syntax, semantics, and examples.

## Playground

```bash
uv run playground/server.py
```

Open <http://localhost:8080>.

## Project layout

- `sloperator.py` — command-line entrypoint
- `sloperator/` — lexer, parser, evaluator, and runner
- `docs/spec.md` — language specification
- `examples/` — example programs
- `tests/` — test suite
- `playground/` — web editor and server
