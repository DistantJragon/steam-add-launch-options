import shlex
from copy import deepcopy

lauptions_t = dict[str, list[str]]

EMPTY_LAUPTIONS: lauptions_t = {
    "EnvironmentVariables": [],
    "Wrappers": [],
    "Arguments": [],
}


def get_empty_lauptions():
    return deepcopy(EMPTY_LAUPTIONS)


def lauptions_to_str(lauptions: lauptions_t) -> str:
    parts: list[str] = []
    for env_var in lauptions.get("EnvironmentVariables", []):
        parts.append(env_var)
    for wrapper in lauptions.get("Wrappers", []):
        parts.append(wrapper)
    if len(parts) > 0:
        parts.append("%command%")
    for argument in lauptions.get("Arguments", []):
        parts.append(argument)
    return shlex.join(parts)


def str_to_lauptions(launch_options_str: str):
    lauptions = get_empty_lauptions()
    parts = shlex.split(launch_options_str)
    # Have to determine what each part is
    # If "%command%" does not appear, then all parts are arguments
    # Else, we assume we start with environment variables, to wrappers, to %command%, to arguments
    command_found = False
    for part in parts:
        if part.lower() == "%command%":
            command_found = True
            break

    parts_mode = "Arguments" if not command_found else "EnvironmentVariables"
    for part in parts:
        if part.lower() == "%command%":
            parts_mode = "Arguments"
            continue
        if "=" not in part and parts_mode == "EnvironmentVariables":
            parts_mode = "Wrappers"
        lauptions[parts_mode].append(part)
    return lauptions


def index_of_env_variable(lauptions: lauptions_t, env_var_name: str) -> int | None:
    for index, env_var in enumerate(lauptions.get("EnvironmentVariables", [])):
        if env_var.startswith(f"{env_var_name}="):
            return index
    return None
