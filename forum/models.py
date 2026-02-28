from django.db import models
from django.contrib.auth.models import User


# Create your models here.

# CATEGORY MODEL
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# QUESTION MODEL
class Question(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='question_images/', blank=True, null=True)
    approved = models.BooleanField(default=False)  # Admin approves
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# COMMENT MODEL
class Comment(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Show first 20 chars
        return self.text[:20]