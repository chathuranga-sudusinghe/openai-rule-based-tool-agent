import re

import pytest

from tools import PROJECT_TITLE, calculator, get_current_time, get_project_info


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 3 * 4", "14"),
        ("(2 + 3) * 4", "20"),
        ("-8 / 2", "-4.0"),
        ("+2.5 + .5", "3.0"),
    ],
)
def test_calculator_evaluates_basic_arithmetic(expression, expected):
    assert calculator(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "__import__('os').system('echo unsafe')",
        "2 ** 8",
        "8 // 2",
        "True + 1",
    ],
)
def test_calculator_rejects_unsupported_or_unsafe_expressions(expression):
    assert calculator(expression) == "Invalid calculator expression."


def test_calculator_handles_division_by_zero():
    assert calculator("1 / 0") == "Calculator error: division by zero."


def test_current_time_has_a_stable_format():
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", get_current_time())


def test_project_info_uses_public_project_title():
    assert PROJECT_TITLE in get_project_info()
