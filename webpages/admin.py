from django.contrib import admin
from .models import Team
from django.utils.html import format_html

# customise the list shown in admin panel.
class TeamAdmin(admin.ModelAdmin):

    def myphoto(self, object):
        return format_html('<img src="{}" width="40"  />'.format(object.photo.url))

    list_display = ['id', 'myphoto', 'first_name', 'last_name', 'role', 'created_date']
    list_display_links = ['id', 'first_name']
    search_fields = ['first_name', 'last_name']
    list_filter = ['role']
    ordering=['id']

admin.site.register(Team, TeamAdmin)