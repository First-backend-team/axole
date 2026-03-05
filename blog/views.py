from django.shortcuts import render, get_object_or_404, redirect
from .models import Tag, About, Author, Post, Profession, Readers



def home_page(request):
    post = Post.objects.all().order_by('-created_at')
    context = {'posts': post}
    return render(request, 'index.html', context)