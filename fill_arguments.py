import inspect
from collections.abc import Callable


def fill_arguments(
    func: Callable[..., None], docstring: str
) -> dict[str, str | int | float | bool]:
    """Fill in the arguments of a function with values provided by the user."""
    signature = inspect.signature(func)
    filled_args: dict[str, str | int | float | bool] = {}
    for param_name, param in signature.parameters.items():
        if param.default is not inspect.Parameter.empty:
            filled_args[param_name] = param.default
        else:
            while True:
                print(f"Parameter '{param_name}' is required. {docstring}")
                user_input = input(f"Enter value for '{param_name}': ")
                try:
                    if param.annotation is int:
                        filled_args[param_name] = int(user_input)
                    elif param.annotation is float:
                        filled_args[param_name] = float(user_input)
                    elif param.annotation is bool:
                        filled_args[param_name] = user_input.lower() in (
                            "true",
                            "1",
                            "yes",
                            "y",
                        )
                    else:
                        filled_args[param_name] = user_input
                    break
                except ValueError:
                    print(
                        f"Invalid input type for '{param_name}'. Expected {param.annotation}. Please try again."
                    )
    return filled_args
