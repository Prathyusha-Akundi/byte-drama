#!/bin/sh
# ./run.sh 1   runs step 1, and so on. Uses a private Blender profile, so your own settings are not touched.
cd "$(dirname "$0")" && case "$1" in [0-9]) f="step$1";; *) f="$1";; esac && mkdir -p "$f"
BLENDER_USER_RESOURCES="$PWD/.blender" /Applications/Blender.app/Contents/MacOS/Blender --background --python-exit-code 1 --python "$f.py" -- "$PWD/$f"
