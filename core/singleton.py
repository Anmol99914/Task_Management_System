import threading


class SingletonMeta(type):
    """Metaclass: any class using it will only ever have one instance."""

    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:  # double-check inside the lock
                    cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]