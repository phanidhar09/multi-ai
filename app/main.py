import subprocess
import sys
import time

from app.common.logger import get_logger
from app.common.custom_exception import CustomException
from dotenv import load_dotenv

load_dotenv()
logger = get_logger(__name__)


def run_api():
    try:
        logger.info("Starting API server...")
        return subprocess.Popen([
            sys.executable,
            "-m",
            "uvicorn",
            "app.backend.api:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8587"
        ])
    except Exception as e:
        logger.error(f"API server failed to start: {e}")
        raise CustomException("API server failed to start", str(e))


def run_ui():
    try:
        logger.info("Starting UI...")
        return subprocess.Popen([
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app/frontend/ui.py"
        ])
    except Exception as e:
        logger.error(f"UI failed to start: {e}")
        raise CustomException("UI failed to start", str(e))


if __name__ == "__main__":

    try:

        api_process = run_api()

        time.sleep(1)

        ui_process = run_ui()

        logger.info("Application started successfully.")

        api_process.wait()
        ui_process.wait()

    except KeyboardInterrupt:
        logger.info("Shutting down services...")
        api_process.terminate()
        ui_process.terminate()

    except Exception as e:
        logger.error(f"Startup failed: {e}")
        print(CustomException("Failed to start application", str(e)))