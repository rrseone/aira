from django.db import models
from django.urls import reverse
from django_editorjs_fields import EditorJsJSONField

from apps.aira.models import BaseModel


class Service(BaseModel):
    is_featured = models.BooleanField(default=False)
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    fontawesome_class = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True, verbose_name='Sort Description')
    content = EditorJsJSONField(blank=True, null=True)
    priority = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

    def get_absolute_url(self):
        return reverse('services:service_detail', kwargs={'slug': self.slug})


class Process(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True, verbose_name='Sort Description')
    priority = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
