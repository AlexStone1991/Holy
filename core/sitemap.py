from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'daily'

    def items(self):
        return ['landing', 'about', 'create_review']

    def location(self, item):
        return reverse(item)

    # Переопределяем URL, чтобы использовать текущий домен
    def get_urls(self, site=None, **kwargs):
        site = type('obj', (object,), {
            'domain': '127.0.0.1:8000',  # Укажите ваш домен
            'name': 'HOLYSTONE Cover Band'
        })
        return super().get_urls(site=site, **kwargs)