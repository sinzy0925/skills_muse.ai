@echo off
cd /d %~dp0
python split_tracks.py %*
pause
