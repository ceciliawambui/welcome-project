from django.db import models

from cloudinary.models import CloudinaryField

class BlogPost(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)
    image = CloudinaryField('image', null=True)

    def __str__(self):
        return self.title


