from django.db import models

class Date(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)


    class Meta:
        abstract = True

class Tag(Date):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Author(Date):
    full_name = models.CharField(max_length=100)
    information = models.TextField()
    image = models.ImageField(upload_to='author/')

    def __str__(self):
        return self.full_name


class Post(Date):
    title1 = models.CharField(max_length=100)
    content1 = models.TextField()
    image1 = models.ImageField(upload_to='post/')

    title2 = models.CharField(max_length=100)
    content2 = models.TextField()
    image2 = models.ImageField(upload_to='post/')

    tag = models.ManyToManyField(Tag)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title1

class Profession(Date):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title

class Readers(Date):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='profession/')

    def __str__(self):
        return self.name

class About(Date):
    title = models.CharField(max_length=100)
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='about/')
    content = models.TextField()

    reader = models.ManyToManyField(Readers)

    def __str__(self):
        return self.title

