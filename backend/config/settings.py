import os
import shutil
import socket

import toml
from loguru import logger

# Get project root directory (two levels up from backend/config/settings.py)
root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
config_file = f"{root_dir}/config.toml"


def load_config():
    # fix: IsADirectoryError: [Errno 21] Is a directory: '/MoneyPrinterTurbo/config.toml'
    if os.path.isdir(config_file):
        shutil.rmtree(config_file)

    if not os.path.isfile(config_file):
        example_file = f"{root_dir}/config.example.toml"
        if os.path.isfile(example_file):
            shutil.copyfile(example_file, config_file)
            logger.info("copy config.example.toml to config.toml")

    logger.info(f"load config from file: {config_file}")

    try:
        _config_ = toml.load(config_file)
    except Exception as e:
        logger.warning(f"load config failed: {str(e)}, try to load as utf-8-sig")
        with open(config_file, mode="r", encoding="utf-8-sig") as fp:
            _cfg_content = fp.read()
            _config_ = toml.loads(_cfg_content)
    return _config_


def save_config():
    with open(config_file, "w", encoding="utf-8") as f:
        _cfg["app"] = app
        _cfg["azure"] = azure
        _cfg["ui"] = ui
        f.write(toml.dumps(_cfg))


# Load environment variables first
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

_cfg = load_config()
app = _cfg.get("app", {})
whisper = _cfg.get("whisper", {})
proxy = _cfg.get("proxy", {})
azure = _cfg.get("azure", {})
ui = _cfg.get("ui", {})

# Helper function to get config with environment variable override
def get_config_value(env_key, config_dict, config_key, default_value=""):
    """Get configuration value with environment variable override priority"""
    env_value = os.getenv(env_key)
    if env_value is not None:
        return env_value
    return config_dict.get(config_key, default_value)

def get_config_int(env_key, config_dict, config_key, default_value=0):
    """Get integer configuration value with environment variable override priority"""
    env_value = os.getenv(env_key)
    if env_value is not None:
        try:
            return int(env_value)
        except ValueError:
            pass
    return config_dict.get(config_key, default_value)

def get_config_float(env_key, config_dict, config_key, default_value=0.0):
    """Get float configuration value with environment variable override priority"""
    env_value = os.getenv(env_key)
    if env_value is not None:
        try:
            return float(env_value)
        except ValueError:
            pass
    return config_dict.get(config_key, default_value)

def get_config_bool(env_key, config_dict, config_key, default_value=False):
    """Get boolean configuration value with environment variable override priority"""
    env_value = os.getenv(env_key)
    if env_value is not None:
        return env_value.lower() in ('true', '1', 'yes', 'on')
    return config_dict.get(config_key, default_value)

hostname = socket.gethostname()

log_level = _cfg.get("log_level", "DEBUG")
listen_host = _cfg.get("listen_host", "0.0.0.0")
listen_port = _cfg.get("listen_port", 8080)
project_name = _cfg.get("project_name", "MoneyPrinterTurbo")
project_description = _cfg.get(
    "project_description",
    "<a href='https://github.com/harry0703/MoneyPrinterTurbo'>https://github.com/harry0703/MoneyPrinterTurbo</a>",
)
project_version = _cfg.get("project_version", "1.2.2")
reload_debug = False

# ImageMagick path configuration (environment variable takes priority)
imagemagick_path = get_config_value("IMAGEMAGICK_PATH", app, "imagemagick_path", "")
if imagemagick_path and os.path.isfile(imagemagick_path):
    os.environ["IMAGEMAGICK_BINARY"] = imagemagick_path

# FFMPEG path configuration (environment variable takes priority)
ffmpeg_path = get_config_value("FFMPEG_PATH", app, "ffmpeg_path", "")
if ffmpeg_path and os.path.isfile(ffmpeg_path):
    os.environ["IMAGEIO_FFMPEG_EXE"] = ffmpeg_path

logger.info(f"{project_name} v{project_version}")
