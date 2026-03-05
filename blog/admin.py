from django.contrib import admin
from .models import Tag, About, Author, Post, Profession, Readers

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('title',)

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('title',)

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name')
    list_display_links = ('id', 'full_name')

@admin.register(Profession)
class ProfessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('title',)

@admin.register(Readers)
class ReadersAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'profession')
    list_display_links = ('id', 'name')

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title1')
    list_display_links = ('title1',)