import logging
import os
import signal
import time


DEFAULT_INTERVAL_SECONDS = 10.0
running = True


def read_interval() -> float:
    raw_value = os.getenv("WORKER_INTERVAL_SECONDS", str(DEFAULT_INTERVAL_SECONDS))

    try:
        interval = float(raw_value)
    except ValueError:
        return DEFAULT_INTERVAL_SECONDS

    return max(interval, 1.0)


def request_shutdown(signum: int, _frame: object) -> None:
    global running
    logging.info("worker shutdown requested", extra={"signal": signum})
    running = False


def run_once() -> None:
    logging.info("worker heartbeat")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    signal.signal(signal.SIGTERM, request_shutdown)
    signal.signal(signal.SIGINT, request_shutdown)

    interval = read_interval()
    logging.info("worker started", extra={"interval_seconds": interval})

    while running:
        run_once()
        time.sleep(interval)


if __name__ == "__main__":
    main()
