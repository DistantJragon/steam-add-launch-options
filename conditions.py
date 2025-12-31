from collections.abc import Callable

CONDITIONS_DICT: dict[str, Callable[..., bool]] = {}


def register_condition(func):
    """Register a condition with a given name."""
    CONDITIONS_DICT[func.__name__] = func
    return func
