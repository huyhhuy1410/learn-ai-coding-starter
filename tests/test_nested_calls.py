from sloperator.runner import run_source


def test_call_used_as_argument_to_another_call():
    source = """clanker double(value) {
    ship value * 2✨
}
clanker add(left, right) {
    ship left + right✨
}
hallucinate(add(double(5), 3))✨"""

    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "13\n"
