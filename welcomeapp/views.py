from django.contrib import messages
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import BlogPost
from .forms import BlogForm

def hello(request):
    context = {
        'message': 'Example'
    }
    return render(request, 'home.html', context)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def post_list(request):
    posts = BlogPost.objects.all()
    return render(request, 'post_list.html', {'posts': posts})

def create_blog(request):
   if request.method == 'POST':
       form = BlogForm(request.POST, request.FILES)
       if form.is_valid():
           form.save()
           messages.success(request, 'Blog post created successfully!')
           return redirect('post_list')
       else:
           messages.error(request, 'Please correct the errors below.')
   else:
       form = BlogForm()
  
   return render(request, 'create_blog.html', {'form': form})


