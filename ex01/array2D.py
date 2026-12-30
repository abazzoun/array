import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Slice a 2D list between the given start and end indices."""
    if (
        not family
        or not isinstance(family, list)
        or not all(isinstance(row, list) for row in family)
    ):
        raise TypeError("family must be a 2D list")
    if not isinstance(start, int) or not isinstance(end, int):
        raise TypeError("start and end must be integers")
    if not all(len(row) == len(family[0]) for row in family):
        raise ValueError("All rows must have the same length in family")

    arr = np.array(family)
    print(f"My shape is : {arr.shape}")
    new_arr = arr[start:end]
    print(f"My new shape is : {new_arr.shape}")

    return new_arr.tolist()


def demonstrate_2d_slicing() -> None:
    """Print valid 2D slices and examples of invalid input handling."""
    family = [[1.80, 78.4],
              [2.15, 102.7],
              [2.10, 98.5],
              [1.88, 75.2]]

    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))

    for call in (
        lambda: slice_me({"ft", 42}, 4, 2),
        lambda: slice_me([[1, 2], [3]], 4, 2)
    ):
        try:
            call()
        except (TypeError, ValueError) as error:
            print(type(error).__name__, error)


if __name__ == "__main__":
    demonstrate_2d_slicing()
