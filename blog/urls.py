from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('articles/',
         views.article_list,
         name='article_list'),

    path('article/<int:id>/',
         views.article_detail,
         name='article_detail'),

    path('about/',
         views.about,
         name='about'),

    path('contact/',
         views.contact,
         name='contact'),
]