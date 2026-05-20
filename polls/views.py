from rest_framework import viewsets, status
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import redirect
from django_filters.rest_framework import DjangoFilterBackend
from .filters import AllProductsFilter
from .models import (
    Languages,
    HeaderLogo,
    HeaderNavbar,
    AllProducts
)
from .serializers import (
    LanguageSerialiser,
    HeaderNavbarSerialiser,
    AllProductsSerializer
)

def home(request):
    return redirect('/api/')
    


class HeaderLogoViewSet(viewsets.ViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]
    def list(self, request):
        logo = HeaderLogo.objects.first()
        if not logo:
            return Response({
                "image": None
            })
        return Response({
            "image": request.build_absolute_uri(logo.logo_img.url)
        })


class LanguagesViewSet(viewsets.ViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]
    def list(self, request):
        languages = Languages.objects.all()
        serializer = LanguageSerialiser(languages, many=True)
        return Response(serializer.data)


class HeaderNavbarViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = HeaderNavbarSerialiser
  
    def get_queryset(self):
        lang = self.request.GET.get('lang')

        if lang:
            return HeaderNavbar.objects.filter(lang=lang).order_by('id')

        return HeaderNavbar.objects.all().order_by('id')

    def create(self, request, *args, **kwargs):

        many = isinstance(request.data, list)

        serializer = self.get_serializer(
            data=request.data,
            many=many
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )





class AllProductsViewSet(viewsets.ModelViewSet):
    queryset = AllProducts.objects.all()
    serializer_class = AllProductsSerializer

    # 🔥 FILTERS
    filter_backends = [DjangoFilterBackend]
    filterset_class = AllProductsFilter

    # 🔥 CREATE (support single + bulk create)
    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)

        serializer = self.get_serializer(
            data=request.data,
            many=many
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )






class PopularItemsViewSet(viewsets.ModelViewSet):
    serializer_class = AllProductsSerializer

    def get_queryset(self):
        lang = self.request.GET.get('lang')

        queryset = AllProducts.objects.filter(is_popular=True)

        if lang:
            queryset = queryset.filter(lang=lang)

        return queryset.order_by('id')