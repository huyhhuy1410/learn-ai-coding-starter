---
name: create-test-program
description: Create a SlopLang example and an exact-output test for a requested language feature
---

# Create a test program

When given a SlopLang feature:

1. Read `docs/spec.md`, especially the sections relevant to the feature, and inspect related examples and tests. Use the specification to determine the expected behavior and output.
2. Add a focused, readable program in `examples/` with a descriptive `.slop` filename. Exercise the requested feature and useful representative cases, and print deterministic output. Follow the syntax and conventions in existing examples.
3. Add a pytest test in `tests/test_example_outputs.py` that reads and runs that example using `sloperator.runner.run_source`. Assert the exact, independently determined stdout, including spaces and trailing newlines, as well as an exit code of `0` and empty stderr. Follow the existing test conventions. `tests/test_examples.py` checks that examples run, but does not replace the exact-output assertion.
4. Run the new test and the relevant example test. After code changes, follow the validation instructions in `AGENTS.md`.

If the implementation disagrees with the specification, report the discrepancy rather than changing the expected output to match an incorrect result. Do not change language behavior unless asked.
