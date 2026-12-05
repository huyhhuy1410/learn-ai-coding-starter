from io import StringIO

from sloperator.evaluator.interpreter import Interpreter
from sloperator.evaluator.values import Builtin, Value
from sloperator.lexer import tokenize
from sloperator.parser import parse


def test_builtin_receives_tuple_of_arguments():
    received: list[tuple[tuple[Value, ...], int]] = []

    def capture(arguments: tuple[Value, ...], line: int) -> Value:
        received.append((arguments, line))
        return None

    interpreter = Interpreter(StringIO())
    interpreter.globals.declare("capture", Builtin("capture", capture), False, 0)
    interpreter.run(parse(tokenize("capture(1, “two”, ✅)✨\ncapture()✨")))

    assert received == [((1, "two", True), 1), ((), 2)]
    assert all(isinstance(arguments, tuple) for arguments, _ in received)
