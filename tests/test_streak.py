import pytest
from streak import longest_positive_streak

def test_empty_list():
    assert longest_positive_streak([]) == 0

def test_no_positive_numbers():
    assert longest_positive_streak([-1, -5, 0, -2]) == 0

def test_all_positive_numbers():
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_single_streak():
    assert longest_positive_streak([-1, 2, 3, 0, -5]) == 2

def test_multiple_streaks_longest_first():
    assert longest_positive_streak([1, 2, 3, 0, 4, 5, -1]) == 3

def test_multiple_streaks_longest_last():
    assert longest_positive_streak([1, 2, -2, 3, 4, 5, 6]) == 4

def test_example_from_prompt():
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_streak_at_beginning():
    assert longest_positive_streak([1, 2, 3, -1, 0, 5]) == 3

def test_streak_at_end():
    assert longest_positive_streak([-2, 0, 1, 2, 3, 4]) == 4

def test_zeros_and_negatives_break_streak():
    assert longest_positive_streak([1, 2, 0, 3, 4, -1, 5]) == 2

def test_single_element_positive():
    assert longest_positive_streak([5]) == 1

def test_single_element_zero():
    assert longest_positive_streak([0]) == 0

def test_single_element_negative():
    assert longest_positive_streak([-5]) == 0
