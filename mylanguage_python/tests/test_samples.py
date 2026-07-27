"""
End-to-end tests: run each .myl sample and check its observable result
(printed stdout, and/or the final variable values in its context).

These pin down current runtime behavior so grammar/runtime changes don't
silently regress a working sample.
"""
import os
import sys

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from runtime.interpreter import run_file

SAMPLES_DIR = os.path.join(_ROOT, "samples")


def _sample(name: str) -> str:
    return os.path.join(SAMPLES_DIR, name)


def test_hello(capsys):
    run_file(_sample("hello.myl"))
    out = capsys.readouterr().out.splitlines()
    assert out == [
        "hello",
        "HELLO",
        "hello a",
        "HELLO A",
        "hello",
        "emphasis",
    ]


def test_hello2(capsys):
    run_file(_sample("hello2.myl"))
    out = capsys.readouterr().out.splitlines()
    assert out == [
        "hello",
        "world",
        "HELLO WORLD!",
        "HELLO WORLD!",
        "a: 0",
        "a: 1",
        "a: 11",
        "b (should be 11)111",
        "b++ (should be 11)111",
        "b (should be 12)112",
        "++b (should be 13)113",
        "b (should be 13)113",
        "a: 111",
        "b: 113",
        "100",
        "101",
        "11",
        "-11",
    ]


def test_fibonacci():
    ctx = run_file(_sample("fibonacci.myl"))
    assert ctx.variables == {
        "fib0": 0, "fib1": 1, "fib2": 1, "fib3": 2, "fib4": 3,
        "fib5": 5, "fib6": 8, "fib7": 13, "fib8": 21, "fib9": 34,
        "fib10": 55, "fib20": 6765,
    }


def test_prog2():
    ctx = run_file(_sample("prog2_myl.myl"))
    v = ctx.variables
    assert v["A"] == 25
    assert v["B"] == 35
    assert v["F"] == 55          # bif(10) -> fibonacci-style recursion
    assert v["emulexp"] == 36    # exponent binds tighter than multiply
    assert v["exp_2_4"] == 16
    assert v["exp_3_6"] == 729
    assert v["xx_m2"] == 0 and v["xx_m3"] == 1 and v["xx_m5"] == 4


def test_prog3_nested_funcdecl():
    ctx = run_file(_sample("prog3_myl.myl"))
    assert ctx.variables == {"H": 6, "I": 120}


def test_prog4_nested_funcdecl_calls_sibling():
    ctx = run_file(_sample("prog4_myl.myl"))
    assert ctx.variables == {"H": 12, "I": 120}


def test_prog5_deeply_nested_funcdecl():
    ctx = run_file(_sample("prog5_myl.myl"))
    assert ctx.variables == {"H": 12, "I": 120, "J": 135, "K": 260}


def test_prog6():
    ctx = run_file(_sample("prog6_myl.myl"))
    assert ctx.variables == {"PF": 10}


def test_prog7(capsys):
    run_file(_sample("prog7_myl.myl"))
    out = capsys.readouterr().out.splitlines()
    assert out == [
        "zappem",
        "zappem",
        "",
        "Hello World",
        "Hello World",
        "",
        "10",
        "10",
        "=====-----=====",
        "=====-----=====",
        "=====-----=====",
        "=====-----=====",
        "=====-----=====",
    ]


@pytest.mark.parametrize("name", [
    "hello.myl", "hello2.myl", "fibonacci.myl", "prog2_myl.myl",
    "prog3_myl.myl", "prog4_myl.myl", "prog5_myl.myl", "prog6_myl.myl",
    "prog7_myl.myl",
])
def test_all_samples_run_without_error(name):
    run_file(_sample(name))
