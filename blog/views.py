from django.shortcuts import render, get_object_or_404, redirect
from .models import Tag, About, Author, Post, Profession, Readers



def home_page(request):
    post = Post.objects.all().order_by('-created_at')
    context = {'posts': post}
    return render(request, 'index.html', context)


def about_page(request):
    about = About.objects.all()
    context = {'abouts': about}
    return render(request, 'about.html', context)


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    tag = Tag.objects.all()

    context = {'posts': post, 'tags': tag}
    return render(request, 'blog-single.html', context)