from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User
from .forms import UserCreationForm, UserChangeForm


class UserAdmin(BaseUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm

    fieldsets = (
        ("User Info", {"fields":("username", "email")}),
        ("User Permissions", {"fields":("is_active", "is_staff", "is_superuser")}),
    )

    add_fieldsets = (
        ("User Creation", {"fields":("username", "email", "password1", "password2")}),
    )

    list_display = ["username", "email", "is_active", "is_staff", "is_superuser"]
    search_fields = ["username", "email"]
    list_filter = ["is_active", "is_staff", "is_superuser"]

admin.site.unregister(Group)
admin.site.register(User, UserAdmin)