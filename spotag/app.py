import json
import pathlib

from spotag import log
from spotag.models import Config

# use app.<name> to access config
HOME_DIR = pathlib.Path.home()
CONFIG_DIR = pathlib.Path.joinpath(HOME_DIR, ".spotag")
CONFIG_FILE = pathlib.Path.joinpath(CONFIG_DIR, "config.json")
ROOT_DIR = pathlib.Path.cwd()

config = Config("", "")


class SpotdlConfigError(Exception):
    pass


class SpotagConfigError(Exception):
    pass


def _fallback_read_from_spotdl():
    global config
    try:
        with open(HOME_DIR / ".spotdl" / "config.json", "r") as f:
            data = json.load(f)
            config = Config.from_dict(data)
    except (json.decoder.JSONDecodeError, FileNotFoundError):
        raise SpotdlConfigError("Failed to read Spotdl config")


def _read_config(path):
    global config
    try:
        with open(path, "r") as f:
            data = json.load(f)
            config = Config(**data)
            if config.client_id == "" or config.client_secret == "":
                raise SpotagConfigError("Missing client_id or client_secret")
    except (json.decoder.JSONDecodeError, FileNotFoundError):
        raise SpotagConfigError("Failed to read Spotag config")


def _write_config(path, data: Config):
    with open(path, "w") as f:
        f.write(json.dumps(data.dict, indent=4))


def init():
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    try:
        _read_config(CONFIG_FILE)
    except SpotagConfigError:
        log.info("Spotag config not found, trying spotdl config")
        try:
            _fallback_read_from_spotdl()
            log.info("Spotag config not found, creating config from spotdl")
            _write_config(CONFIG_FILE, config)
        except SpotdlConfigError:
            log.info("Spotdl config not found, creating sample config")
            _write_config(CONFIG_FILE, config)
            raise SpotagConfigError(f"Failed to read config, add api keys here: {CONFIG_FILE}")

    log.info(f"Using config({CONFIG_FILE}): {config}")


init()
