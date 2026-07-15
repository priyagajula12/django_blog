from django.db import models  # pyright: ignore[reportMissingModuleSource]
from django.contrib.auth.models import User  # pyright: ignore[reportMissingModuleSource]
from PIL import Image
# Create your models here.

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    image=models.ImageField(default='default.jpg',upload_to='profile_pics')

    def __str__(self):
        return f'{self.user.username} Profile'
    
    def save(self): # this method runs after our model is saved
        super().save() # Run parent class save routine first
        img = Image.open(self.image.path) # Open file path of current saved avatar image
        # If the image dimension width or height exceeds 300 pixels:
        if img.height > 300 or img.width > 300:
            output_size = (300, 300)
            img.thumbnail(output_size) # Downscale the image dimensions proportionally
            img.save(self.image.path)  # Overwrite original large file with tiny file
