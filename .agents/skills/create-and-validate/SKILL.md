---
name: create-and-validate
description: Create a SlopLang example and exact-output test, then validate the project
---

# Create and validate

When given a SlopLang feature:

1. Load the `create-test-program` skill using the skill tool and follow its instructions for the requested feature.
2. Once the example and test are complete, load the `validate` skill using the skill tool and follow its instructions.
3. Summarize the example and test, validation results, and any discrepancies or failures.

If a skill cannot be loaded or its approval is denied, stop and report the blocker rather than skipping it.
