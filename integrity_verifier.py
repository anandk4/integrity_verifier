
import hashlib
import logging
from pathlib import Path

BASE_DIR = Path.cwd().resolve()

log_dir = BASE_DIR / "logs"
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    filename=log_dir / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def safe_verify_file(relative_path):

    try:
        target = (BASE_DIR / relative_path).resolve()

        # Check whether file is inside workspace
        target.relative_to(BASE_DIR)

        if not target.exists() or not target.is_file():
            logging.warning(f"File not found: {target}")
            return None

        # Generate SHA-256 hash
        digest = hashlib.sha256(
            target.read_bytes()
        ).hexdigest()

        logging.info(
            f"Verified {target.name} | SHA256: {digest}"
        )

        return digest

    except ValueError:
        logging.error(
            f"[SECURITY ALERT] Path traversal: {relative_path}"
        )
        raise ValueError("Path traversal security violation!")

    except OSError as e:
        logging.error(f"File operation failed: {e}")
        return None


if __name__ == "__main__":
    try:
        result = safe_verify_file("data/sample.csv")

        if result:
            print("File Verified Successfully!")
            print("SHA-256:", result)
        else:
            print("File verification failed.")

    except ValueError as e:
        print(e)
