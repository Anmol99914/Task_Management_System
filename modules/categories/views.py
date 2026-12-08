from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .repositories import CategoryRepository
from .serializers import CategorySerializer
from .services import CategoryNotFound, CategoryService
from rest_framework.generics import GenericAPIView
from .models import Category
service = CategoryService(CategoryRepository())


class CategoryListCreateView(GenericAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    def get(self, request):
        categories = service.list_categories()
        return Response(CategorySerializer(categories, many=True).data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)  # invalid -> 400
        category = service.create_category(serializer.validated_data)
        return Response(CategorySerializer(category).data, status=status.HTTP_201_CREATED)


class CategoryDetailView(APIView):
    def _get_or_404(self, pk):
        try:
            return service.get_category(pk), None
        except CategoryNotFound as exc:
            return None, Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        category, error = self._get_or_404(pk)
        if error:
            return error
        return Response(CategorySerializer(category).data)

    def put(self, request, pk, partial=False):
        category, error = self._get_or_404(pk)
        if error:
            return error
        serializer = CategorySerializer(category, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        updated = service.update_category(pk, serializer.validated_data)
        return Response(CategorySerializer(updated).data)

    def patch(self, request, pk):
        return self.put(request, pk, partial=True)

    def delete(self, request, pk):
        category, error = self._get_or_404(pk)
        if error:
            return error
        service.delete_category(pk)
        return Response(status=status.HTTP_204_NO_CONTENT)