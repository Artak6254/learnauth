from django.contrib import admin
from .models import HeaderNavbar, HeaderSubNavbar, HeaderLogo

# Register your models here.

class HeaderSubNavbarInline(admin.TabularInline):
    model = HeaderSubNavbar
    # verbose_name = ""        # Մեկ օբյեկտի անունը (դատարկ)
    # verbose_name_plural = "" # Դատարկ է դարձնում վերնագիրը
    extra = 1

@admin.register(HeaderNavbar)
class HeaderNavbarAdmin(admin.ModelAdmin):
    inlines = [HeaderSubNavbarInline]
    list_display = ['label', 'route', 'lang']

admin.site.register(HeaderLogo)
admin.site.register(HeaderSubNavbar)
