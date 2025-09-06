from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'specialization', 'license_number', 'phone_number', 'is_available', 'created_at')
    list_filter = ('specialization', 'is_available', 'created_at', 'user')
    search_fields = ('first_name', 'last_name', 'license_number', 'phone_number', 'email')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('user', 'first_name', 'last_name', 'specialization', 'license_number')
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'email', 'address')
        }),
        ('Professional Information', {
            'fields': ('years_of_experience', 'education', 'bio', 'consultation_fee', 'is_available')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )