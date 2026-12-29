from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def zooming(pixels: np.ndarray) -> None:
    """Zoom animal.jpeg by slicing it's pixels array."""
    gray = np.mean(pixels, axis=2).astype(np.uint8)
    cropped = gray[200:600, 400:800]

    print("New shape after slicing: ", cropped.shape)
    print(cropped)

    plt.imshow(cropped, cmap="gray")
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
        zooming(pixels)
    except (ValueError, IndexError) as error:
        print(f"Error processing image: {error}")


if __name__ == "__main__":
    main()
