from collections.abc import Callable

import vdf

import lauptions

actions_t = dict[str, tuple[Callable[..., None], str]]

ACTIONS_DICT: actions_t = {}


def register_action(func: Callable[..., None], docstring: str = ""):
    """Register an action with a given name."""
    if func.__name__ in ACTIONS_DICT:
        raise ValueError(f"Action '{func.__name__}' is already registered.")
    ACTIONS_DICT[func.__name__] = (func, docstring)
    return func


def get_registered_actions():
    """Get the dictionary of registered actions."""
    return ACTIONS_DICT


@register_action
def insert_component(
    game: vdf.VDFDict, component_name: str, component_value: str, position: int = -1
):
    """Insert a component into the game's launch options."""
    if component_name not in lauptions.get_empty_lauptions():
        raise ValueError(f"Invalid component name: {component_name}")
    env_var_parts = []
    if component_name == "EnvironmentVariables":
        env_var_parts = component_value.split("=", 1)
        if len(env_var_parts) != 2 or not env_var_parts[0]:
            raise ValueError(
                "Environment variable must be in the form 'NAME=VALUE'.")
    launch_options = game.get("LaunchOptions", "")
    lauptions_obj = lauptions.str_to_lauptions(launch_options)
    curr_component_values = lauptions_obj[component_name]
    if position < 0:
        position = len(curr_component_values) + 1 + position
    if position < 0 or position > len(curr_component_values):
        raise IndexError("Position out of range for environment variables.")
    if len(env_var_parts) == 2:
        env_var_index = lauptions.index_of_env_variable(
            lauptions_obj, env_var_parts[0])
        if env_var_index is not None:
            remove_component_by_index(
                game, "EnvironmentVariables", env_var_index)
            launch_options = game.get("LaunchOptions", "")
            lauptions_obj = lauptions.str_to_lauptions(launch_options)
            curr_component_values = lauptions_obj["EnvironmentVariables"]
            if env_var_index < position:
                position -= 1
    curr_component_values.insert(position, component_value)
    game["LaunchOptions"] = lauptions.lauptions_to_str(lauptions_obj)


@register_action
def remove_component_by_index(game: vdf.VDFDict, component_name: str, index: int):
    """Remove an environment variable from the game's launch options by index."""
    launch_options = game.get("LaunchOptions", "")
    lauptions_obj = lauptions.str_to_lauptions(launch_options)
    curr_component_values = lauptions_obj[component_name]
    if index < 0:
        index = len(curr_component_values) + index
    if index < 0 or index >= len(curr_component_values):
        raise IndexError("Index out of range for environment variables.")
    del curr_component_values[index]
    game["LaunchOptions"] = lauptions.lauptions_to_str(lauptions_obj)


@register_action
def clear_component(game: vdf.VDFDict, component_name: str):
    """Clear all components of a given type from the game's launch options."""
    launch_options = game.get("LaunchOptions", "")
    lauptions_obj = lauptions.str_to_lauptions(launch_options)
    lauptions_obj[component_name] = []
    game["LaunchOptions"] = lauptions.lauptions_to_str(lauptions_obj)


@register_action
def remove_env_variable_by_name(game: vdf.VDFDict, env_var_name: str):
    """Remove an environment variable from the game's launch options."""
    launch_options = game.get("LaunchOptions", "")
    lauptions_obj = lauptions.str_to_lauptions(launch_options)
    curr_env_vars = lauptions_obj["EnvironmentVariables"]
    new_env_vars = [
        ev for ev in curr_env_vars if not ev.startswith(f"{env_var_name}=")]
    lauptions_obj["EnvironmentVariables"] = new_env_vars
    game["LaunchOptions"] = lauptions.lauptions_to_str(lauptions_obj)


@register_action
def finalize_launch_options(game: vdf.VDFDict):
    """Finalize the game's launch options by removing empty components."""
    launch_options = game.get("LaunchOptions", "")
    if len(launch_options.strip()) == 0:
        del game["LaunchOptions"]
