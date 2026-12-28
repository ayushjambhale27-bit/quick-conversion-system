import contextlib
import io
from unittest.mock import patch

from converter import (
    celsius_to_fahrenheit,
    km_to_miles,
    kg_to_pounds,
    main,
)


def check(name, condition):
    if condition:
        print(f"PASS: {name}")
    else:
        print(f"FAIL: {name}")
        raise SystemExit(1)


# 1–3: conversion functions return numbers and print nothing.
for name, func, value, expected in [
    ("Celsius conversion returns 212", celsius_to_fahrenheit, 100, 212.0),
    ("Kilometers conversion returns about 6.21", km_to_miles, 10, 6.21371),
    ("Kilograms conversion returns about 22.05", kg_to_pounds, 10, 22.0462),
]:
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        result = func(value)
    check(
        name,
        isinstance(result, (int, float))
        and abs(result - expected) < 0.0001
        and captured.getvalue() == "",
    )


def run_menu(inputs):
    output = io.StringIO()
    with patch("builtins.input", side_effect=inputs):
        with contextlib.redirect_stdout(output):
            main()
    return output.getvalue()


# 4–6: invalid input is handled without a traceback.
blank_output = run_menu(["1", "", "4"])
check("Blank input shows a clear error", "cannot be blank" in blank_output.lower())

text_output = run_menu(["1", "abc", "4"])
check("Text input shows a clear error", "valid number" in text_output.lower())

unknown_output = run_menu(["9", "4"])
check("Unknown menu choice shows a clear message", "invalid choice" in unknown_output.lower())
