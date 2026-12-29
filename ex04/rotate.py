import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def transpose(pixels: np.ndarray) -> None:
    """Transpose a piece of the animal.jpeg to rotate it."""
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


def main():
    """The main."""
    try:
        pixels = ft_load("animal.jpeg")
        print(pixels)
    except (FileNotFoundError, PermissionError, ValueError) as error:
        print(f"Error loading image: {error}")
        return

    try:
        transpose(pixels)
    except (ValueError, IndexError) as error:
        print(f"Error processing image: {error}")


if __name__ == "__main__":
    main()
