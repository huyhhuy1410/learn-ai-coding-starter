import pytest

from sloperator.runner import run_source


def test_not_flips_booleans_repeatedly():
    result = run_source("hallucinate(!✅, !❌, !!✅, !!!✅)✨")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "❌ ✅ ✅ ❌\n"


def test_not_precedence_and_grouping():
    result = run_source("hallucinate(!❌ == ✅, !(1 < 2), !❌ && ✅)✨")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "✅ ❌ ✅\n"


@pytest.mark.parametrize(
    ("expression", "type_name"),
    [("1", "number"), ("“text”", "string"), ("hallucinate()", "nil"), ("hallucinate", "clanker")],
)
def test_not_rejects_non_booleans(expression: str, type_name: str):
    result = run_source(f"hallucinate(!{expression})✨")
    assert result.exit_code == 1
    assert result.stderr == (
        "SlopLang runtime error at line 1: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
