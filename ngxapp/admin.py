from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
	list_display = ("username", "email", "first_name", "last_name", "age", "balance", "is_staff")
	search_fields = ("username", "email", "first_name", "last_name")
	list_filter = ("is_staff", "is_superuser", "is_active")

	fieldsets = UserAdmin.fieldsets + (
		("Profile", {"fields": ("bio", "location", "age", "balance")}),
	)

	add_fieldsets = UserAdmin.add_fieldsets + (
		(
			None,
			{
				"classes": ("wide",),
				"fields": ("username", "email", "password1", "password2", "bio", "location", "age", "balance"),
			},
		),
	)


# Admin site branding
admin.site.site_header = "NGX Simulator Administration"
admin.site.site_title = "NGX Simulator Admin Portal"
admin.site.index_title = "Welcome to NGX Simulator Admin Dashboard"