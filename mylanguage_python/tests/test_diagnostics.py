"""
Tests for runtime/diagnostics.py -- the parse-only syntax checker the LSP
server uses to produce VSCode diagnostics.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from runtime.diagnostics import check_source

SAMPLES_DIR = os.path.join(_ROOT, "samples")


def _sample_source(name: str) -> str:
    with open(os.path.join(SAMPLES_DIR, name), encoding="utf-8") as f:
        return f.read()


def test_all_samples_have_no_syntax_issues():
    for name in os.listdir(SAMPLES_DIR):
        issues = check_source(_sample_source(name))
        assert issues == [], f"{name} unexpectedly reported: {issues}"


def test_missing_function_keyword_is_reported():
    source = """
    declare program: broken
    {
        declare
        {
            x := 1;
        }
    }
    """
    issues = check_source(source)
    assert len(issues) >= 1
    assert issues[0].line == 5
    assert "function" in issues[0].message


def test_dangling_operator_is_reported():
    source = """
    declare program: broken
    {
        {
            x := 1 +;
        }
    }
    """
    issues = check_source(source)
    assert len(issues) >= 1
    assert issues[0].line == 5


def test_unterminated_block_is_reported():
    source = """
    declare program: broken
    {
        {
            x := 1;
        }
    """
    issues = check_source(source)
    assert len(issues) >= 1


def test_check_source_never_raises_on_garbage_input():
    # Parse-only checking must be safe to run on every keystroke, including
    # on input that isn't valid MyLanguage at all.
    for garbage in ["", "{{{{", "declare declare declare", "\x00\x01"]:
        check_source(garbage)  # should not raise
