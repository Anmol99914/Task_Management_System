from .models import Category


class CategoryRepository:
    def get_all(self):
        return Category.objects.all()

    def get_by_id(self, pk):
        return Category.objects.filter(pk=pk).first()

    def create(self, **data):
        return Category.objects.create(**data)

    def update(self, category, **data):
        for field, value in data.items():
            setattr(category, field, value)
        category.save()
        return category

    def delete(self, category):
        category.delete()