import logging
import os
import shutil
import time
from pathlib import Path

import paramiko
from dotenv import load_dotenv


# =====================================================
# LOAD ENVIRONMENT VARIABLES
# =====================================================

load_dotenv()

SFTP_HOST = os.getenv("SFTP_HOST")
SFTP_PORT = int(os.getenv("SFTP_PORT", 22))
SFTP_USERNAME = os.getenv("SFTP_USERNAME")
SFTP_PASSWORD = os.getenv("SFTP_PASSWORD")
REMOTE_DIRECTORY = os.getenv("REMOTE_DIRECTORY")

SOURCE_DIRECTORY = Path("data/input")
SENT_DIRECTORY = Path("data/sent")
LOG_DIRECTORY = Path("logs")

SOURCE_DIRECTORY.mkdir(parents=True, exist_ok=True)
SENT_DIRECTORY.mkdir(parents=True, exist_ok=True)
LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)


# =====================================================
# LOGGING CONFIGURATION
# =====================================================

logging.basicConfig(
    filename=LOG_DIRECTORY / "sftp_transfer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =====================================================
# FILE VALIDATION
# =====================================================

def is_file_ready(file_path: Path, wait_time=5) -> bool:
    """
    Checks whether the file size remains stable.
    Prevents uploading partially copied files.
    """
    try:
        initial_size = file_path.stat().st_size
        time.sleep(wait_time)
        final_size = file_path.stat().st_size

        return initial_size == final_size

    except Exception as error:
        logging.error(f"Error checking file readiness: {error}")
        return False


# =====================================================
# SFTP CONNECTION
# =====================================================

def create_sftp_connection():
    """
    Creates and returns an SFTP connection.
    """

    transport = paramiko.Transport((SFTP_HOST, SFTP_PORT))

    transport.connect(
        username=SFTP_USERNAME,
        password=SFTP_PASSWORD
    )

    sftp = paramiko.SFTPClient.from_transport(transport)

    return transport, sftp


# =====================================================
# FILE UPLOAD
# =====================================================

def upload_file(file_path: Path, sftp):
    """
    Uploads a single file to the SFTP server.
    """

    remote_path = f"{REMOTE_DIRECTORY}/{file_path.name}"

    try:
        logging.info(f"Uploading: {file_path.name}")
        print(f"Uploading: {file_path.name}")

        sftp.put(str(file_path), remote_path)

        logging.info(f"Upload completed: {file_path.name}")
        print(f"Upload completed: {file_path.name}")

        destination = SENT_DIRECTORY / file_path.name

        shutil.move(str(file_path), str(destination))

        logging.info(f"Moved to sent folder: {file_path.name}")
        print(f"Moved to sent folder: {file_path.name}")

    except Exception as error:
        logging.error(f"Upload error ({file_path.name}): {error}")
        print(f"Upload error ({file_path.name}): {error}")


# =====================================================
# PROCESS DIRECTORY
# =====================================================

def process_files():
    """
    Processes all files from the input directory.
    """

    files = [f for f in SOURCE_DIRECTORY.iterdir() if f.is_file()]

    if not files:
        print("No files found.")
        logging.info("No files found.")
        return

    transport = None
    sftp = None

    try:
        print("Connecting to SFTP server...")
        logging.info("Connecting to SFTP server...")

        transport, sftp = create_sftp_connection()

        print("SFTP connection established.")
        logging.info("SFTP connection established.")

        for file_path in files:

            if is_file_ready(file_path):
                upload_file(file_path, sftp)

            else:
                logging.warning(f"File not ready: {file_path.name}")
                print(f"File not ready: {file_path.name}")

    except paramiko.AuthenticationException:
        logging.error("Authentication failed.")
        print("Authentication failed.")

    except Exception as error:
        logging.error(f"SFTP process error: {error}")
        print(f"SFTP process error: {error}")

    finally:

        if sftp:
            sftp.close()

        if transport:
            transport.close()

        logging.info("Connection closed.")
        print("Connection closed.")


# =====================================================
# ENTRY POINT
# =====================================================

if __name__ == "__main__":
    process_files()