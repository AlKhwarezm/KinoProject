from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from apps.accounts.models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ("id", "email", "username", "full_name", "is_staff", "is_active")
    search_fields = ("email", "username", "full_name")
    ordering = ("id",)

    fieldsets = UserAdmin.fieldsets + (
        ("Additional Info", {"fields": ("full_name",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Additional Info", {"fields": ("email", "full_name")}),
    )