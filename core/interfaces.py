from abc import ABC, abstractmethod


class BaseRepository(ABC):
    """Contract that every repository must follow."""

    @abstractmethod
    def get_all(self):
        ...

    @abstractmethod
    def get_by_id(self, entity_id):
        """Return the entity, or None if it does not exist."""

    @abstractmethod
    def create(self, **data):
        ...

    @abstractmethod
    def update(self, entity, **data):
        ...

    @abstractmethod
    def delete(self, entity):
        ...