@echo off
cd /d "%~dp0"
python -X utf8 pieces\christmas-tree\piece.py --player pygame
if errorlevel 1 pause
