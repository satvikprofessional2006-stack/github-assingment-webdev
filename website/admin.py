from django.contrib import admin

from .models import Repository


class RepositoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'language', 'stars', 'forks', 'updated_at')
    list_filter = ('language', 'owner')
    search_fields = ('name', 'description')


admin.site.register(Repository, RepositoryAdmin)
