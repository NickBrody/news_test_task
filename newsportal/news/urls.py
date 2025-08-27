from django.urls import path
from .views import GenerateNewsAPIView, NewsListAPIView, NewsListView

urlpatterns = [
    path('', NewsListAPIView.as_view(), name='news-list'),
    path('generate/', GenerateNewsAPIView.as_view(), name='generate-news'),

]