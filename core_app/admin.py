from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Clinic, User

# Make the Clinic table visible
admin.site.register(Clinic)

# Make our Custom User table with roles visible
admin.site.register(User, UserAdmin)