import os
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


def open_video(
    client: KeyframeProClient,
    file_path: str,
    empty_project: bool = False,
    viewer_index: int = 0,
):
    """Open a video by starting a project, importing the media, and assigning it to a viewer."""
    if empty_project:
        client.new_project(empty=True)
    source = client.import_file(file_path=file_path)

    # Extract an ID if import_file returns a dict/object so it can be sent to the viewer
    source_id = None
    if isinstance(source, dict):
        source_id = source.get("id")
    elif hasattr(source, "id"):
        source_id = source.id

    if source_id:
        client.set_active_in_viewer(source_id, viewer_index)
    return source


if __name__ == "__main__":
    # Example usage: python startup.py <video_file_path>
    if len(sys.argv) < 2:
        logger.error("Usage: python startup.py <video_file_path>")
        sys.exit(1)

    video_file_list = sys.argv[1].split(';')
    client = wait_for_keyframe_client(timeout=15.0)

    for file in video_file_list:
        if not os.path.exists(file):
            logger.error(f"File does not exist: {file}")
            continue

        open_video(client, file)
        logger.info(f"Successfully opened video: {file}")