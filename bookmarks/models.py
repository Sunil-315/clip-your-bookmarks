from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Bookmark(models.Model):
    CATEGORY_CHOICES = [
        ('work', 'Work'),
        ('office', 'Office'),
        ('home', 'Tools'),
        ('fun', 'Learning'),
    ]
    
    url = models.URLField(max_length=200)
    title = models.CharField(max_length=100)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='work')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('bookmark-detail', kwargs={'pk': self.pk})