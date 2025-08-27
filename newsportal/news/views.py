import random
from django.shortcuts import render
from django.utils import timezone
from rest_framework import generics
from rest_framework.response import Response
from .models import News
from rest_framework.views import APIView
from .serializers import NewsSerializer
from django.views.generic import ListView

class NewsListAPIView(generics.ListAPIView):
    queryset = News.objects.order_by('-created_at')[:10]
    serializer_class = NewsSerializer


class GenerateNewsAPIView(APIView):
    def post(self, request):
        titles = ["Breaking News!", "Срочно в эфир", "Громкое событие", "Апдейт", "Что-то произошло"]
        content = ["Содержимое новости номер 1", "Текст номер 2", "Какая-то инфа..."]

        news = News.objects.create(
            title=random.choice(titles),
            content=random.choice(content),
            created_at=timezone.now()
        )
        return Response({"id": news.id, "title": news.title})

class NewsListView(ListView):
    model = News
    template_name = "news/news_index.html"