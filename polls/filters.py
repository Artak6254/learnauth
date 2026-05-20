import django_filters
from .models import AllProducts


class AllProductsFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name="product_price", lookup_expr="gte")
    max_price = django_filters.NumberFilter(field_name="product_price", lookup_expr="lte")

    class Meta:
        model = AllProducts
        fields = {
            "category": ["exact"],
            "sub_category": ["exact"],
            "lang": ["exact"],
            "is_popular": ["exact"],
        }