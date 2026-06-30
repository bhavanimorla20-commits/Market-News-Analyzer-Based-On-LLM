from django.contrib import admin
from .models import UserRegistrationModel

@admin.register(UserRegistrationModel)
class UserRegistrationAdmin(admin.ModelAdmin):
    list_display = ('loginid', 'name', 'email', 'mobile', 'city', 'state', 'status')
    search_fields = ('loginid', 'name', 'email', 'mobile', 'city')
    list_filter = ('city', 'state', 'status')
    ordering = ('loginid',)