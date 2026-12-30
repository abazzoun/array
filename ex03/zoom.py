import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def display_zoomed_crop(pixels: np.ndarray) -> None:
    """Display a grayscale crop of the image at an enlarged scale."""
    gray = np.mean(pixels, axis=2).astype(np.uint8)
    cropped = gray[200:600, 400:800]

    print("New shape after slicing: ", cropped.shape)
    print(cropped)

    plt.imshow(cropped, cmap="gray")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()


def main() -> None:
    """Load the example image and display its zoomed crop."""
    try:
        pixels = ft_load("animal.jpeg")
        print(pixels)
    except (FileNotFoundError, PermissionError, ValueError) as error:
        print(f"Error loading image: {error}")
        return

    try:
        display_zoomed_crop(pixels)
    except (ValueError, IndexError) as error:
        print(f"Error processing image: {error}")


if __name__ == "__main__":
    main()
