from django.urls import path
from .views import home_page,about_page, post_detail

urlpatterns = [
    path('', home_page, name='home'),
    path("about/",about_page,name="about"),
    path("post/<int:pk>",post_detail,name="detail"),
]