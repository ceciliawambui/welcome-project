from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello, name='hello'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blogs/', views.post_list, name='post_list'),
    path('create-blog/', views.create_blog, name='create_blog'),
]

