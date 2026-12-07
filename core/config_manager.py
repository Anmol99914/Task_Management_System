import os

from .singleton import SingletonMeta


class ConfigManager(metaclass=SingletonMeta):
    """Shared application configuration, loaded once."""

    def __init__(self):
        self.min_title_length = int(os.getenv("MIN_TITLE_LENGTH", 3))
        self.max_description_length = int(os.getenv("MAX_DESCRIPTION_LENGTH", 1000))