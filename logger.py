from exceptions import LogWriterError
from datetime import datetime


def log_event(message, level="INFO"):
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("system.log", "a") as log_file:
            log_file.write(f"[{timestamp}]{level}: {message}\n")
    
    except IOError as e:
        raise LogWriterError(f"Failed to write to log file: {e}") from e