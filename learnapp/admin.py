from django.contrib import admin
from learnapp.models import UserDetails

# Register your models here.
class UserDetailsAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'city', 'user_type')
    list_editable = ('user_type',)

admin.site.register(UserDetails,UserDetailsAdmin)