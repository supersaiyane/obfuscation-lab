@echo off
echo [*] Cleaning...
rmdir /s /q build dist
del /q *.spec

echo [*] Building with PyInstaller...
pyinstaller --onefile --noconsole dwagent_obfuscation_lab.py

echo [*] Done. Check dist folder.
pause