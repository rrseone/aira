from django.db import models
from django.urls import reverse
from django_editorjs_fields import EditorJsJSONField
from stdimage import StdImageField

from apps.aira.models import BaseModel
from apps.aira.utils import UploadToPathAndRename


class ProjectCategory(BaseModel):
    is_featured = models.BooleanField(default=False)
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True, verbose_name='Sort Description')
    priority = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


class Project(BaseModel):
    is_featured = models.BooleanField(default=False)
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    featured_image = StdImageField(
        upload_to=UploadToPathAndRename('featured_image'),
        variations={
            'large': (1200, 630, True),
            'medium': (600, 315, True),
            'small': (200, 105, True),
        },
        delete_orphans=True,
        null=True,
    )
    description = models.TextField(blank=True, null=True, verbose_name='Sort Description')
    category = models.ManyToManyField(ProjectCategory, related_name='projects')
    content = EditorJsJSONField(blank=True, null=True)
    priority = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.title

    def categories(self):
        return ProjectCategory.objects.filter(id__in=self.category.all())

    class Meta:
        ordering = ['-created_at']

    def get_absolute_url(self):
        return reverse('projects:project_detail', kwargs={'slug': self.slug})
