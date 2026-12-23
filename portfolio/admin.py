from django.contrib import admin
from .models import Header, AboutMe, Collaboration, Portfolio
# Register your models here.


@admin.register(Header)
class HeaderAdmin(admin.ModelAdmin):
    list_display = ["h1"]

@admin.register(AboutMe)
class HeaderAdmin(admin.ModelAdmin):
    list_display = ["h2"]

@admin.register(Collaboration)
class HeaderAdmin(admin.ModelAdmin):
    list_display = ["h2"]

@admin.register(Portfolio)
class HeaderAdmin(admin.ModelAdmin):
    list_display = ["title"]