import sys
import logging
from keyframe_pro.keyframe_pro_client import KeyframeProClient

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    # Example usage: python startup.py <video_file_path>
    if len(sys.argv) < 2:
        logger.error("Usage: python startup.py <video_file_path>")
        sys.exit(1)

    video_file_path = sys.argv[1]
    #TODO