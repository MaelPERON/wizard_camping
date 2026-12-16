import sys
import time
import logging
from keyframe_pro.keyframe_pro_client import KeyframeProClient

logger = logging.getLogger(__name__)

def wait_for_keyframe_client(timeout: float = 15.0) -> KeyframeProClient:
    """Polls Keyframe Pro until the socket connects AND the server initializes."""
    client = KeyframeProClient()
    start_time = time.time()

    while time.time() - start_time < timeout:
        if client.connect() and client.initialize():
            return client
        time.sleep(0.5)

    raise TimeoutError("Timed out waiting for Keyframe Pro server to initialize.")

if __name__ == "__main__":
    # Example usage: python startup.py <video_file_path>
    if len(sys.argv) < 2:
        logger.error("Usage: python startup.py <video_file_path>")
        sys.exit(1)

    video_file_path = sys.argv[1]
    #TODO