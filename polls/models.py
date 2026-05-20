from django.db import models

# Create your models here.


class Languages(models.Model):
    code = models.CharField(max_length=10, null=True, blank=True)
    name = models.CharField(max_length=50, default="")

    def __str__(self):
        return f"{self.name} ({self.code})"


class HeaderLogo(models.Model):
    logo_img = models.FileField(upload_to="images/")

    def __str__(self):
        return "logo_img"


class HeaderNavbar(models.Model):
    label = models.CharField(max_length=20)
    route = models.CharField(max_length=20, null=True, blank=True)
    lang = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.label}"


class HeaderSubNavbar(models.Model):
    label = models.CharField(max_length=20)
    route = models.CharField(max_length=20)
    lang = models.CharField(max_length=10, null=True, blank=True)
    sub_nav_bar = models.ForeignKey(
        HeaderNavbar,
        on_delete=models.CASCADE,
        related_name="subnavbar",
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.label}"


class AllProducts(models.Model):
    product_image = models.FileField(upload_to="images/", null=True, blank=True)
    product_name = models.CharField(max_length=255, null=True, blank=True)
    product_price = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    product_description = models.TextField(null=True, blank=True)
    category = models.CharField(max_length=100, null=True, blank=True)
    sub_category = models.CharField(max_length=100, null=True, blank=True)
    is_popular = models.BooleanField(default=False)
    lang = models.CharField(max_length=10, null=True, blank=True)

    def __str__(self):
        return f"{self.product_name}"
