from a_config import directory_output_files

import logging
import os


log_file_name = directory_output_files / "api-scraper.log"

# Levels: DEBUG (everything), INFO, WARNING, ERROR, CRITICAL
# normal use: INFO


def setup_logging():
    # Set up logging configuration
    logging.basicConfig(
        # level=logging.INFO,
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),  # Output to console
            logging.FileHandler(log_file_name),  # Log to a file
        ],
    )
