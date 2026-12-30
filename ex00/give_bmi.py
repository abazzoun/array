import math

import numpy as np


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Calculate the Body Mass Index (BMI) for each person."""
    if not isinstance(height, list) or not isinstance(weight, list):
        raise TypeError("height and weight must be lists")
    if not all(type(x) in (int, float) for x in height):
        raise TypeError("height must contain only integers or floats")
    if not all(type(x) in (int, float) for x in weight):
        raise TypeError("weight must contain only integers or floats")
    if len(height) != len(weight):
        raise ValueError("height and weight must have the same length")
    if not all(
        type(x) is int or math.isfinite(x)
        for x in height + weight
    ):
        raise ValueError("height and weight values must be finite")
    if not all(x > 0 for x in height + weight):
        raise ValueError("height and weight values must be greater than zero")

    h = np.array(height)
    w = np.array(weight)
    bmi = w / (h ** 2)

    return bmi.tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    "Return a boolean list indicating whether each BMI exceeds the limit."
    if type(limit) is not int:
        raise TypeError("limit must be an integer")
    if not isinstance(bmi, list):
        raise TypeError("bmi must be list")
    if not all(type(x) in (int, float) for x in bmi):
        raise TypeError("bmi must contain only integers or floats")
    if not all(
        type(x) is int or math.isfinite(x)
        for x in bmi
    ):
        raise ValueError("bmi values must be finite")

    return (np.array(bmi) > limit).tolist()


def test() -> None:
    """Test."""
    print(give_bmi([1.75, 1.80], [68, 81]))
    print(apply_limit([22.2, 25.0], 24))

    for call in (
        lambda: give_bmi([1.7], [60, 70]),
        lambda: give_bmi([0], [60]),
        lambda: apply_limit([22, "25"], 24),
    ):
        try:
            call()
        except (TypeError, ValueError) as error:
            print(type(error).__name__, error)


if __name__ == "__main__":
    test()
