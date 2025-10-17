from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    # Fields to display in admin list view
    list_display = ('username', 'first_name', 'second_name', 'sir_name', 'email', 'phone', 'dob', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'dob')

    # Fields grouped in admin form
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {
            'fields': (
                'first_name', 'second_name', 'sir_name', 'email',
                'phone', 'dob', 'street', 'house_number'
            )
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )

    # Fields shown when adding a new user
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username', 'first_name', 'second_name', 'sir_name', 'email',
                'phone', 'dob', 'street', 'house_number',
                'password1', 'password2', 'is_staff', 'is_active'
            ),
        }),
    )

    search_fields = ('username', 'email', 'first_name', 'sir_name', 'phone')
    ordering = ('username',)


# Register model with admin site
admin.site.register(CustomUser, CustomUserAdmin)
