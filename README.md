# DWAgent Obfuscation Lab (Windows + Linux)

## 🎯 Purpose
This lab simulates how an obfuscated DWAgent (remote control agent) could be used to bypass process restrictions like those in Safe Exam Browser (SEB). It is intended for **red-team** and **defensive validation** only.

## ✅ Key Features
- Python-based launcher for DWAgent
- Silent background execution
- Build scripts for Windows and Linux (PyInstaller)
- Log file obfuscation and fake process naming
- Ready for PyArmor + UPX wrapping

## 🔧 Setup Instructions

### 1. Install Python and Requirements
```bash
pip install pyinstaller
```

### 2. Place DWAgent Binary
Download from https://www.dwservice.net/en/download.html and rename to `dwagent.exe` or `dwagent` based on your OS.

### 3. Build Executable

#### On Windows
```cmd
build.bat
```

#### On Linux/macOS
```bash
bash build.sh
```

### 4. Run Final EXE or Binary
```bash
# Windows
dist\WindowsDriverUpdate.exe

# Linux
chmod +x dist/linux_dwagent_runner
./dist/linux_dwagent_runner
```

Log file is written to:
- `C:\Temp\.svcdbg.log` on Windows
- `/tmp/.svcdbg.log` on Linux

## 🧪 Simulation Goals
- Evaluate SEB or endpoint protection's ability to detect renamed, packed, or wrapped DWAgent
- Build test cases for AppLocker, Defender, Sysmon, etc.
- Train detection on wrapped DWAgent behaviors

## 📁 Folder Structure
- `dwagent_obfuscation_lab.py`: Core logic (cross-platform launcher)
- `build.bat`: Windows PyInstaller build script
- `build.sh`: Linux PyInstaller build script
- `dwagent.exe` / `dwagent`: DWAgent binary to be launched
- `dist/`: Output folder
- `logs/`: Hidden runtime logs