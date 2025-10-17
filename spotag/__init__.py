import logging
import os

logLevel = logging.ERROR
if os.getenv("DEV", False):
    logLevel = logging.DEBUG

logging.basicConfig(
    level=logLevel,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

log = logging.getLogger("spotag")
