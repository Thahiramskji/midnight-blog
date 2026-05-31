from django.shortcuts import render, get_object_or_404
from .models import Article


def home(request):

    articles = Article.objects.all().order_by('-created_at')[:3]

    return render(
        request,
        'home.html',
        {
            'articles': articles
        }
    )


def article_list(request):

    articles = Article.objects.all().order_by('-created_at')

    return render(
        request,
        'article_list.html',
        {
            'articles': articles
        }
    )


def article_detail(request, id):

    article = get_object_or_404(
        Article,
        id=id
    )

    return render(
        request,
        'article_detail.html',
        {
            'article': article
        }
    )


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')