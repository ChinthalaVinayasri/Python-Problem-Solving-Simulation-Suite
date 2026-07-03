import numpy as np


def apply_filter(image, kernel):
    # I turn the input into numpy arrays first so the math stays easy
    image = np.array(image)
    kernel = np.array(kernel)

    rows, cols = image.shape

    # Zero padding keeps the output size the same as the input
    padded = np.pad(image, 1, mode="constant", constant_values=0)

    flipped_kernel = np.flip(kernel, axis=(0, 1))

    output = np.zeros((rows, cols), dtype=int)

    for i in range(rows):
        for j in range(cols):
            window = padded[i:i + 3, j:j + 3]
            value = np.sum(window * flipped_kernel)

            # Pixel values should stay between 0 and 255
            output[i, j] = int(np.clip(value, 0, 255))

    return output


def main():
    rows = int(input("Enter number of rows in image: "))
    cols = int(input("Enter number of columns in image: "))

    print("\nEnter image values row by row:")
    img_rows = []

    for i in range(rows):
        row = list(map(int, input(f"Row {i + 1}: ").split()))
        img_rows.append(row)

    print("\nEnter 3x3 kernel values row by row:")
    ker_rows = []

    for i in range(3):
        row = list(map(int, input(f"Kernel Row {i + 1}: ").split()))
        ker_rows.append(row)

    image = np.array(img_rows)
    kernel = np.array(ker_rows)

    result = apply_filter(image, kernel)

    print("\nFiltered Image:")
    print(result)


if __name__ == "__main__":
    main()
