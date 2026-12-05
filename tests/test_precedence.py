import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt
from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("expression", "expected", "multiplication_side"),
    [
        ("2 + 3 * 4", "14\n", "right"),
        ("2 * 3 + 4", "10\n", "left"),
    ],
)
def test_multiplication_precedes_addition(expression: str, expected: str, multiplication_side: str):
    (statement,) = parse(tokenize(f"{expression}✨"))
    assert isinstance(statement, ExprStmt)
    addition = statement.expression
    assert isinstance(addition, Binary)
    assert addition.operator.type is TokenType.PLUS
    multiplication = getattr(addition, multiplication_side)
    assert isinstance(multiplication, Binary)
    assert multiplication.operator.type is TokenType.STAR

    result = run_source(f"hallucinate({expression})✨")
    assert result.stderr == ""
    assert result.stdout == expected
