from django.views.generic import TemplateView
from apps.blog.models import Post
from django.contrib.auth import get_user_model

User = get_user_model()


class HomePageView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_posts'] = Post.objects.active().filter(status='published').order_by('-is_featured',
                                                                                              '-published_date')[:2]
        return context
