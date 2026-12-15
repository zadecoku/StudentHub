from django.contrib import admin

from apps.accounts.models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Minimal internal view. Django Admin is enabled only in local development (ADR-012).

    The password hash is never displayed or editable here.
    """

    list_display = ("email", "is_active", "is_staff", "date_joined")
    search_fields = ("email",)
    ordering = ("-date_joined",)
    fields = (
        "email",
        "is_active",
        "is_staff",
        "is_superuser",
        "groups",
        "user_permissions",
        "public_id",
        "date_joined",
        "last_login",
    )
    readonly_fields = ("public_id", "date_joined", "last_login")
    filter_horizontal = ("groups", "user_permissions")
