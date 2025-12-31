import vdf

my_localconfig = "/home/jacob/.local/share/Steam/userdata/157297913/config/localconfig.vdf"

localconfig = None
with open(my_localconfig, "r") as f:
    localconfig = vdf.load(f, mapper=vdf.VDFDict)

print(localconfig["UserLocalConfigStore"]
      ["Software"]["Valve"]["Steam"]["apps"])

# Write back to file in current directory
with open("localconfig_out.vdf", "w") as f:
    vdf.dump(localconfig, f, pretty=True)
