"""
AYAN SQUAD BOT - Launcher
Starts AYAN_squad_bot.py and restarts it automatically only if it crashes.

Keep this manager as main.py. The bot code is in AYAN_squad_bot.py.
"""

import signal
import subprocess
import sys
import time
from pathlib import Path

BOT_FILE = "AYAN_squad_bot.py"
RETRY_DELAY_SECONDS = 5
STOP_WAIT_SECONDS = 15

child = None
shutdown_requested = False


def stop_bot():
    global child
    if child is None or child.poll() is not None:
        return

    print("[AYAN] Stopping the squad bot...", flush=True)
    child.terminate()
    try:
        child.wait(timeout=STOP_WAIT_SECONDS)
    except subprocess.TimeoutExpired:
        print("[AYAN] Bot did not stop; forcing shutdown.", flush=True)
        child.kill()
        child.wait()


def handle_shutdown(signum, frame):
    global shutdown_requested
    shutdown_requested = True
    stop_bot()


def launch_bot():
    bot_path = Path(__file__).resolve().parent / BOT_FILE
    if not bot_path.is_file():
        print(f"[AYAN] ERROR: {BOT_FILE} not found beside main.py.", flush=True)
        print("[AYAN] Keep AYAN_squad_bot.py next to main.py.", flush=True)
        raise SystemExit(1)

    print(f"[AYAN] Starting {BOT_FILE}...", flush=True)
    return subprocess.Popen(
        [sys.executable, str(bot_path)],
        cwd=str(bot_path.parent),
    )


def main():
    global child
    signal.signal(signal.SIGTERM, handle_shutdown)
    signal.signal(signal.SIGINT, handle_shutdown)

    print("[AYAN] Squad Bot Launcher started.", flush=True)
    print("[AYAN] Bot runs continuously; will auto-restart only if it crashes.", flush=True)

    while not shutdown_requested:
        child = launch_bot()
        while not shutdown_requested and child.poll() is None:
            time.sleep(2)

        if shutdown_requested:
            break

        if child.poll() is not None:
            print(
                f"[AYAN] Bot exited (code {child.returncode}). "
                f"Retrying in {RETRY_DELAY_SECONDS} seconds...",
                flush=True,
            )

        time.sleep(RETRY_DELAY_SECONDS)

    print("[AYAN] Launcher stopped.", flush=True)


if __name__ == "__main__":
    main()
