
from django.contrib import admin
from .models import Profile, ActivityRecord


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'contact_number', 'created_at')
    list_filter = ('role',)
    search_fields = ('user__username', 'user__email')


@admin.register(ActivityRecord)
class ActivityRecordAdmin(admin.ModelAdmin):
    list_display = ('activity_name', 'user', 'activity_type', 'duration_minutes', 'recorded_at')
    list_filter = ('activity_type',)
    search_fields = ('activity_name', 'user__username')
