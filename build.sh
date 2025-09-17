#!/bin/bash
echo "[*] Cleaning old builds..."
rm -rf build dist *.spec

echo "[*] Building executable with PyInstaller..."
pyinstaller --onefile dwagent_obfuscation_lab.py

echo "[*] Done. Output in dist/"