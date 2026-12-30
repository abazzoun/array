import numpy as np
from PIL import Image, UnidentifiedImageError


def ft_load(path: str) -> np.ndarray:
    """Load an image and return its RGB pixel data as Numpy array."""
    try:
        with Image.open(path) as image:
            print(f"The format of the image is {image.format}")
            pixels = np.array(image.convert("RGB"))
            print(f"The shape of the image is {pixels.shape}")
            return pixels

    except FileNotFoundError:
        raise FileNotFoundError(f"Image not found: {path}")
    except PermissionError:
        raise PermissionError(f"Permission denied: {path}")
    except UnidentifiedImageError:
        raise ValueError(f"Unsupported or invalid image: {path}")
    except OSError as error:
        raise ValueError(f"Cannot load image: {error}")


def main() -> None:
    """Load and print the example image, reporting expected loading errors."""
    try:
        print(ft_load("landscape.jpg"))
    except (FileNotFoundError, PermissionError, ValueError) as error:
        print(error)


if __name__ == "__main__":
    main()
