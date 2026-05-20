from rest_framework import serializers
from .models import Languages, HeaderNavbar, HeaderSubNavbar, AllProducts,HeaderLogo


class LanguageSerialiser(serializers.ModelSerializer):
    class Meta:
        model = Languages
        fields = ["id", "code"]


class HeaderSubNavbarSerialiser(serializers.ModelSerializer):
    class Meta:
        model = HeaderSubNavbar
        fields = ["id", "label", "route", "lang"]


class HeaderNavbarSerialiser(serializers.ModelSerializer):

    subnavbar = HeaderSubNavbarSerialiser(many=True, required=False)

    class Meta:
        model = HeaderNavbar
        fields = ['id', 'label', 'route', 'lang', 'subnavbar']

    def create(self, validated_data):
        subnavbar_data = validated_data.pop('subnavbar', [])

        navbar = HeaderNavbar.objects.create(**validated_data)

        for subnav in subnavbar_data:
            HeaderSubNavbar.objects.create(
                sub_nav_bar=navbar,
                **subnav
            )

        return navbar

    def update(self, instance, validated_data):
        subnavbar_data = validated_data.pop('subnavbar', None)

        # update parent fields
        instance.label = validated_data.get('label', instance.label)
        instance.route = validated_data.get('route', instance.route)
        instance.lang = validated_data.get('lang', instance.lang)
        instance.save()

        # update nested subnavbar
        if subnavbar_data is not None:

            # delete old subnavbars
            instance.subnavbar.all().delete()

            # create new ones
            for subnav in subnavbar_data:
                HeaderSubNavbar.objects.create(
                    sub_nav_bar=instance,
                    **subnav
                )

        return instance


class HeaderLogoSerialiser(serializers.ModelSerializer):
    class Meta:
        model = HeaderLogo
        fields = "__all__"


class AllProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AllProducts
        fields = "__all__"
