from sloperator.runner import run_source


def test_false_loop_condition_skips_body():
    result = run_source("ralph ❌ { hallucinate(“never”)✨ }")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == ""
