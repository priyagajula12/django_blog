from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
# Create your models here.
class Post(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField()
    date_posted=models.DateTimeField(default=timezone.now)
    author=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    
    # to let django know how to find the location(URL) to a specific post
    #first we're going to be getting the URL of a particular route and in-order to do this we need to use the reverse function
    def get_absolute_url(self):
        return reverse('post-detail',kwargs={'pk':self.pk})




