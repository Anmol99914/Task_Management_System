from .repositories import CategoryRepository


class CategoryNotFound(Exception):
    pass


class CategoryService:
    def __init__(self, repository=None):
        # Dependency injection: the repository is passed in, so it can be swapped or mocked
        self.repository = repository or CategoryRepository()

    def list_categories(self):
        return self.repository.get_all()

    def get_category(self, pk):
        category = self.repository.get_by_id(pk)
        if category is None:
            raise CategoryNotFound(f"Category {pk} not found")
        return category

    def create_category(self, data):
        return self.repository.create(**data)

    def update_category(self, pk, data):
        category = self.get_category(pk)
        return self.repository.update(category, **data)

    def delete_category(self, pk):
        category = self.get_category(pk)
        self.repository.delete(category)