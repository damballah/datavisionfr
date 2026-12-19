@echo off
rem Lance DataVision France sur ce PC (necessite Python).
cd /d "%~dp0"
start "" http://localhost:8000
python serveur.py 8000
