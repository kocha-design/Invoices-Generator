# templates_store/models.py
from django.db import models


class InvoiceTemplate(models.Model):
    TIER_CHOICES = [
        ('free', 'Free'),
        ('premium', 'Premium'),
    ]

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    tier = models.CharField(max_length=10, choices=TIER_CHOICES, default='free')
    preview_image = models.ImageField(upload_to='template_previews/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['tier', 'name']

    def __str__(self):
        return f"{self.name} ({self.tier})"