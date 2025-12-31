import vdf

import actions

localconfig_location = input(
    "Enter the path to your Steam localconfig.vdf file:\n")

localconfig = None
try:
    with open(localconfig_location, "r") as f:
        localconfig = vdf.load(f)
except FileNotFoundError:
    print(f"Could not find file at {localconfig_location}")
    exit(1)

apps = None
try:
    apps = localconfig["UserLocalConfigStore"]["Software"]["Valve"]["Steam"]["apps"]
except KeyError:
    print("Could not find apps in localconfig.vdf")
    exit(1)

for app_id, game in apps.items():
    game["AppID"] = app_id
    actions_dict = actions.get_registered_actions()
    actions_dict["clear_component"][0](game, "EnvironmentVariables")
    actions_dict["insert_component"][0](
        game,
        component_name="EnvironmentVariables",
        component_value="OBS_VKCAPTURE=1",
        position=-1,
    )
    actions_dict["clear_component"][0](game, "Wrappers")
    actions_dict["insert_component"][0](
        game,
        component_name="Wrappers",
        component_value="game-performance",
        position=-1,
    )
    actions_dict["insert_component"][0](
        game,
        component_name="Wrappers",
        component_value="djn-obs-wrapper",
        position=-1,
    )
    actions_dict["insert_component"][0](
        game,
        component_name="Wrappers",
        component_value="mangohud",
        position=-1,
    )
    actions_dict["finalize_launch_options"][0](game)
    del game["AppID"]

with open("localconfig_out.vdf", "w") as f:
    vdf.dump(localconfig, f, pretty=True)
