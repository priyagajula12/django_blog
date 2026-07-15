from django.contrib import admin  # pyright: ignore[reportMissingModuleSource]
from .models import Post


# Register your models here.

admin.site.register(Post)
