#!/bin/bash
cd "$(dirname "$0")"
python3 split_tracks.py "$@"
read -r -p "Enter で閉じます " _