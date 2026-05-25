from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Post, Comment


def register_view(request):

    if request.method == "POST":

        username = request.POST['username']

        password = request.POST['password']

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('/login/')

    return render(request, 'register.html')


def login_view(request):

    if request.method == "POST":

        username = request.POST['username']

        password = request.POST['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/')

    return render(request, 'login.html')


def logout_view(request):

    logout(request)

    return redirect('/login/')


def home(request):

    if request.method == "POST":

        title = request.POST['title']

        content = request.POST['content']

        Post.objects.create(
            user=request.user,
            title=title,
            content=content
        )

    posts = Post.objects.all().order_by('-id')

    return render(request, 'home.html', {
        'posts': posts
    })


def detail(request, id):

    post = Post.objects.get(id=id)

    comments = Comment.objects.filter(post=post)

    if request.method == "POST":

        text = request.POST['text']

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

    return render(request, 'detail.html', {
        'post': post,
        'comments': comments
    })


def delete_post(request, id):

    post = Post.objects.get(id=id)

    post.delete()

    return redirect('/')