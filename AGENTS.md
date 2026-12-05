# Repository guidance

## Project layout

- `sloperator.py` is the CLI; `sloperator/runner.py` connects the lexer, parser, and evaluator.
- `tests/` contains the test suite, `examples/` contains SlopLang programs, and `playground/` contains the web playground.

## Validation

Run `uv run ruff format` after any code changes.

Run from the project root:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

## Regression tests

Add a regression test when fixing a bug or changing language behavior.
Run the comparison precedence regression tests with:

```bash
uv run pytest tests/test_comparisons.py
```

## Language behavior

See the [SlopLang specification](docs/spec.md).
