import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Invert the color of the image received."""
    result = 255 - array
    plt.imshow(result)
    plt.show()
    return result


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keep only the red channel of the image received."""
    result = array.copy()
    result[:, :, 1] = result[:, :, 1] * 0
    result[:, :, 2] = result[:, :, 2] * 0
    plt.imshow(result)
    plt.show()
    return result


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keep only the green channel of the image received."""
    result = array.copy()
    result[:, :, 0] = result[:, :, 0] - result[:, :, 0]
    result[:, :, 2] = result[:, :, 2] - result[:, :, 2]
    plt.imshow(result)
    plt.show()
    return result


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keep only the blue channel of the image received."""
    result = np.zeros_like(array)
    result[:, :, 2] = array[:, :, 2]
    plt.imshow(result)
    plt.show()
    return result


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Convert the image to grayscale using the channel average."""
    grey = np.mean(array, axis=2).astype(array.dtype)
    result = np.empty_like(array)
    result[:, :, 0] = grey
    result[:, :, 1] = grey
    result[:, :, 2] = grey
    plt.imshow(result)
    plt.show()
    return result


def main() -> None:
    """Load and display the image with each color filter."""
    try:
        array = ft_load("landscape.jpg")
    except (FileNotFoundError, PermissionError, ValueError) as error:
        print(f"Error loading image: {error}")
        return

    try:
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
    except (
        TypeError, ValueError, IndexError, RuntimeError, OSError
    ) as error:
        print(f"Error applying image filters: {error}")


if __name__ == "__main__":
    main()
