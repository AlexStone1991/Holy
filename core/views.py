from django.shortcuts import render, HttpResponse, redirect
from .models import Reviews, Song, VideoVK
from .forms import ReviewForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Count, Sum, Prefetch
from django.shortcuts import get_object_or_404
from django.views import View
from django.urls import reverse_lazy, reverse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from datetime import datetime, time, timedelta
from django.utils import timezone
from django.views.generic import TemplateView, ListView, DetailView, CreateView


class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        videos = VideoVK.objects.filter(is_active=True)
        context["videos"] = videos
        return context 

class TrackListView(TemplateView):
    template_name = 'track_list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Используем list() чтобы принудительно загрузить данные
        pop_songs = Song.objects.filter(genre='pop', is_active=True).order_by('artist', 'title')
        rock_songs = Song.objects.filter(genre='rock', is_active=True).order_by('artist', 'title')
        retro_songs = Song.objects.filter(genre='retro', is_active=True).order_by('artist', 'title')
        
        context.update({
            'pop_songs': pop_songs,
            'rock_songs': rock_songs, 
            'retro_songs': retro_songs,
        })
        return context

class LandingView(TemplateView):
    template_name = 'landing.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        show_all = self.request.GET.get('show_all', False)
        all_reviews = Reviews.objects.filter(status='published')
        total_reviews = all_reviews.count()
        reviews = all_reviews[:6] if not show_all else all_reviews

        context.update({
            'reviews': reviews,
            'show_all': show_all,
            'total_reviews': total_reviews,
        })
        return context
    
class ThanksViews(TemplateView):
    template_name = 'thanks.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if kwargs["source"]:
            source = kwargs["source"]
            if source == "create_reviews":
                context["title"] = "Спасибо за отзыв!"
                context["message"] = ("Ваш отзыв был успешно отправлен и находится на модедарцию, после проверки он будет опубликован.")
        else:
            context["title"] = "Спасибо!"
            context["message"] = "Спасибо за обращение!"
            
        return context

class ReviewsCreateView(CreateView):
    model = Reviews
    form_class = ReviewForm
    template_name = "create_review.html"
    success_url = reverse_lazy('thanks', kwargs={'source': 'create_review'})

    def form_valid(self, form):
        messages.success(self.request, "Ваш отзыв отправлен на модерацию.")
        return super().form_valid(form)