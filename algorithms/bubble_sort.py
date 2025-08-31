def bubble_sort(arr):
    """Yield (arr, color_map) at each meaningful step for animation.

    color_map maps indices to semantic color keys (see utils/colors.py):
    - 'compare' (elements being compared)
    - 'swap' (elements that just swapped)
    - 'sorted' (elements confirmed sorted)
    """
    n = len(arr)
    if n <= 1:
        yield arr, {i: 'sorted' for i in range(n)}
        return

    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            # highlight comparison
            yield list(arr), {j: 'compare', j + 1: 'compare'}
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                # show the swap
                yield list(arr), {j: 'swap', j + 1: 'swap'}
        # mark the tail as sorted
        sorted_map = {k: 'sorted' for k in range(n - i - 1, n)}
        yield list(arr), sorted_map
        if not swapped:
            break
    yield list(arr), {k: 'sorted' for k in range(n)}