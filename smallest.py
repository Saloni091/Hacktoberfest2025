def smallest_product(A, B):
    # Both arrays must be non-empty
    if not A or not B:
        raise ValueError("Both arrays must be non-empty.")

    # Get candidate products from combinations of ends
    candidates = [
        A[0] * B[0],
        A[0] * B[-1],
        A[-1] * B[0],
        A[-1] * B[-1]
    ]

    # Return the smallest product
    return min(candidates)
