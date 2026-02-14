from django.db import models

# Create your models here.
class blog(models.Model):
    blog_name=models.CharField()
    description=models.CharField()
    def __str__(self):
        return self.blog_name
class comments(models.Model):
    comments=models.CharField()
    blog=models.ForeignKey(blog, on_delete=models.CASCADE, related_name="comments")
    def __str__(self):
        return self.comments