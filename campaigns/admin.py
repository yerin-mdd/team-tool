from django.contrib import admin

from .models import Campaign


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ("name", "channel", "start_date", "budget", "status", "manager")
    list_filter = ("channel", "status")
    search_fields = ("name", "manager")
