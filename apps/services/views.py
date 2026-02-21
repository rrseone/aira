import random

from django.views.generic import ListView, DetailView, TemplateView

from apps.services.models import Service, Process


class ServiceListView(ListView):
    model = Service
    template_name = 'services/service_list.html'
    context_object_name = 'services'
    paginate_by = 9

    def get_queryset(self):
        services = Service.objects.active()
        for service in services:
            service.icon_class = random.randint(1, 3)
        return services

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        processes = list(Process.objects.active())

        for process in processes:
            process.random_class = random.randint(1, 4)

        context['processes'] = processes
        return context


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'services/service_detail.html'
    context_object_name = 'service'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Service.objects.active()

    def get_context_data(self, **kwargs):
        context = super(ServiceDetailView, self).get_context_data(**kwargs)
        context['processes'] = Process.objects.active()
        return context


class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context