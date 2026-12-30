import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def display_transposed_crop(pixels: np.ndarray) -> None:
    """Display a grayscale crop with its rows and columns transposed."""
    gray = np.mean(pixels, axis=2).astype(np.uint8)
    cropped = gray[200:600, 400:800]
    transposed = np.zeros((400, 400), dtype=np.uint8)
    for i in range(400):
        for j in range(400):
            transposed[i][j] = cropped[j][i]

    print("New shape after Transpose: ", transposed.shape)
    print(transposed)

    plt.imshow(transposed, cmap="gray")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()


def main() -> None:
    """Load the example image and display its transposed crop."""
    try:
        pixels = ft_load("animal.jpeg")
        print(pixels)
    except (FileNotFoundError, PermissionError, ValueError) as error:
        print(f"Error loading image: {error}")
        return

    try:
        display_transposed_crop(pixels)
    except (ValueError, IndexError) as error:
        print(f"Error processing image: {error}")


if __name__ == "__main__":
    main()
