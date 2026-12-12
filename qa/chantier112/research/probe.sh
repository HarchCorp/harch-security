#!/bin/bash
# probe.sh URL -> "width height duration codec"
u="$1"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,codec_name -show_entries format=duration -of csv=p=0 "$u" 2>/dev/null | tr '\n' ' '
echo
