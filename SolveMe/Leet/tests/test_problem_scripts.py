import importlib.util
from functools import lru_cache
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=None)
def load_module(filename: str):
    path = ROOT_DIR / filename
    spec = importlib.util.spec_from_file_location(filename.replace(".", "_"), path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot import {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_two_sum_basic_pair_found():
    problem1 = load_module("1.py")
    assert problem1.two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_two_sum_returns_empty_when_no_pair():
    problem1 = load_module("1.py")
    assert problem1.two_sum([1, 2, 3], 7) == []


def test_longest_palindrome_handles_multiple_valid_answers():
    problem5 = load_module("5.py")
    assert problem5.longest_palindrome("babad") in {"bab", "aba"}


def test_longest_palindrome_prefers_longer_sequence():
    problem5 = load_module("5.py")
    assert problem5.longest_palindrome("cbbd") == "bb"


def test_reverse_integer_with_positive_value():
    problem7 = load_module("7.py")
    assert problem7.reverse_integer(321) == 123


def test_reverse_integer_negative_and_overflow():
    problem7 = load_module("7.py")
    assert problem7.reverse_integer(-120) == -21
    assert problem7.reverse_integer(1534236469) == 0
