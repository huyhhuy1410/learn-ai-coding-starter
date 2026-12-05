import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 < 2 == ✅", "✅"),
        ("✅ == 1 <= 2", "✅"),
        ("2 > 1 != ❌", "✅"),
        ("❌ != 2 >= 1", "✅"),
        ("1 + 1 < 3 == ✅ && ✅", "✅"),
        ("1 < 2 == 3 < 4", "✅"),
        ("1 < (2 == 2)", None),
    ],
)
def test_comparison_precedence(expression: str, expected: str | None):
    result = run_source(f"hallucinate({expression})✨")
    if expected is None:
        assert result.exit_code == 1
        assert "operands of '<' must be numbers" in result.stderr
    else:
        assert result.exit_code == 0
        assert result.stderr == ""
        assert result.stdout == f"{expected}\n"
