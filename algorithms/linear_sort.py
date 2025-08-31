def linear_sort(arr):
    """Selection-style linear sort visualizer generator.

    Yields (arr, color_map) where color keys are:
    - 'min'  -> current minimum (yellow)
    - 'compare' -> element being compared (red)
    - 'swap' -> elements that were swapped (green)
    - 'sorted' -> elements already in final position (green)
    """
    n = len(arr)
    for i in range(n):
        min_idx = i
        # highlight the current index as tentative minimum
        yield list(arr), {i: 'min'}
        for j in range(i + 1, n):
            # compare j with current min
            yield list(arr), {min_idx: 'min', j: 'compare'}
            if arr[j] < arr[min_idx]:
                min_idx = j
                yield list(arr), {min_idx: 'min'}
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            yield list(arr), {i: 'swap', min_idx: 'swap'}
        # mark sorted portion
        yield list(arr), {k: 'sorted' for k in range(i + 1)}
    yield list(arr), {k: 'sorted' for k in range(n)}