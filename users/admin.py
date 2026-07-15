from django.contrib import admin  # pyright: ignore[reportMissingModuleSource]
from .models import Profile
# Register your models here.
admin.site.register(Profile)