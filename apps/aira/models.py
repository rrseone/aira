from django.db import models
from apps.aira.middlewares import get_current_user
from django.conf import settings

from apps.aira.utils import UploadToPathAndRename

User = settings.AUTH_USER_MODEL


class BaseModelManager(models.Manager):

    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)

    def active(self):
        return self.get_queryset().filter(is_active=True)


class BaseModel(models.Model):
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)
    created_by = models.ForeignKey(
        User,
        related_name="created_%(class)s",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        editable=False,
    )
    updated_by = models.ForeignKey(
        User,
        related_name="updated_%(class)s",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        editable=False,
    )

    objects = BaseModelManager()

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        user = get_current_user()
        if user and user.is_authenticated:
            if not self.pk:
                self.created_by = user
            self.updated_by = user
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        self.is_deleted = True
        super().save(*args, **kwargs)
        return


class OptionText(BaseModel):
    key = models.SlugField(max_length=255, unique=True)
    value = models.CharField(max_length=255, null=True)
    priority = models.SmallIntegerField(default=0)

    def __str__(self):
        return self.key

    class Meta:
        verbose_name = "Option"
        verbose_name_plural = "Options"
        ordering = ['priority', 'key']


class OptionFile(BaseModel):
    key = models.SlugField(max_length=255, unique=True)
    caption = models.CharField(max_length=255, blank=True, null=True)
    file = models.FileField(
        upload_to=UploadToPathAndRename('files'),
        blank=True, null=True
    )
    priority = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.key

    class Meta:
        verbose_name = "File"
        verbose_name_plural = "Files"
        ordering = ['priority', 'key']
