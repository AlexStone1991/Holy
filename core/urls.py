from django.contrib import admin
from django.views.generic.base import TemplateView
from django.contrib.sitemaps.views import sitemap
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from core.sitemap import StaticViewSitemap
from core.views import (
    LandingView,
    ThanksViews,
    ReviewsCreateView,
    AboutView
)

sitemaps = {
    'static': StaticViewSitemap,
}

urlpatterns = [
    path('', LandingView.as_view(), name='landing'),
    path('thanks/<str:source>/', ThanksViews.as_view(), name='thanks'),
    path('about/', AboutView.as_view(), name='about'),
    path('create_reviews/', ReviewsCreateView.as_view(), name='create_reviews'),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
]