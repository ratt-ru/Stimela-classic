import json
import os
import subprocess
import sys

# QuartiCal takes OmegaConf dot-list arguments (section.option=value), not
# --flags, so each cab parameter name is the QuartiCal option name.
# The image is ghcr.io/shinobi-dosho/quartical, which is not a Stimela-classic
# image, so this script uses only the standard library (no pyyaml).
CONFIG = os.environ["CONFIG"]

with open(CONFIG, "r") as _std:
    cab = json.load(_std)


def fmt(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(fmt(v) for v in value) + "]"
    return str(value)


args = []
for param in cab["parameters"]:
    value = param["value"]
    if value is None:
        continue
    # io parameters arrive as one-element lists; unwrap scalars
    if param["dtype"] in ["file", "str", "int", "float", "bool"] and isinstance(value, (list, tuple)) and len(value) == 1:
        value = value[0]
    args.append("{0}={1}".format(param["name"], fmt(value)))

argv = [cab["binary"]] + args
print("Running: " + " ".join(argv), flush=True)
sys.exit(subprocess.call(argv))
