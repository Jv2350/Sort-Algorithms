from typing import Callable


def parse_range(range_str: str):
    """Parse a range like '1-100' into (min, max). Returns (1,100) fallback."""
    parts = range_str.split('-')
    try:
        if len(parts) == 1:
            return 1, int(parts[0])
        elif len(parts) == 2:
            a = int(parts[0].strip())
            b = int(parts[1].strip())
            if a > b:
                a, b = b, a
            return a, b
    except Exception:
        return 1, 100


def run_sort(root, generator, visualizer, delay, on_complete: Callable):
    """Animate a sorting generator using root.after().

    Returns a handle: {'cancel': <callable>} so callers can stop animation.
    """
    state = {'after_id': None, 'running': True, 'last_arr': None}

    def step():
        if not state['running']:
            return
        try:
            arr, color_map = next(generator)
            state['last_arr'] = arr
            visualizer.draw_array(arr, color_map)
            state['after_id'] = root.after(delay, step)
        except StopIteration:
            if state['last_arr'] is not None:
                visualizer.draw_array(state['last_arr'], {i: 'sorted' for i in range(len(state['last_arr']))})
            state['running'] = False
            on_complete()

    # start animation loop
    state['after_id'] = root.after(0, step)

    def cancel():
        state['running'] = False
        try:
            if state['after_id']:
                root.after_cancel(state['after_id'])
        except Exception:
            pass

    return {'cancel': cancel, 'state': state}