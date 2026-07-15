from django.shortcuts import render,get_object_or_404
from .models import Post
from django.views.generic import (ListView,DetailView,CreateView,UpdateView,DeleteView)
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.contrib.auth.models import User

def home(request):
    context={
        'posts':Post.objects.all(),
        'title':'Home'
    }
    return render(request,'blog/home.html',context)

class PostListView(ListView):
    model=Post
    template_name='blog/home.html'
    context_object_name='posts'
    ordering = ['-date_posted']
    paginate_by = 5

class UserPostListView(ListView):
    model=Post
    template_name='blog/user_posts.html'
    context_object_name='posts'
    paginate_by = 5    
#inorder to modify the query set that this listview return,override a method'get_query_set'
    def get_queryset(self):
        user=get_object_or_404(User,username=self.kwargs.get('username'))
        return Post.objects.filter(author=user).order_by('-date_posted')

class PostDetailtView(DetailView):
    model=Post

class PostCreateView(LoginRequiredMixin,CreateView):  #view with a form where we create a new post
    model = Post
    fields = ['title', 'content'] 
    def form_valid(self,form):# override form_valid method
        form.instance.author=self.request.user #before submitting form take that instance set author= current logged in user
        return super().form_valid(form) #running form valid method on parents class
    
class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):  #view with a form where we create a new post
    model = Post
    fields = ['title', 'content'] 
    def form_valid(self,form):# override form_valid method
        form.instance.author=self.request.user #before submitting form take that instance set author= current logged in user
        return super().form_valid(form) #running form valid method on parents class
    def test_func(self):# UserPassesTestMixin will run this
        post=self.get_object()#method of the updateview
        if post.author==self.request.user:
            return True
        return False

class PostDeletetView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model=Post
    success_url='/'
    def test_func(self):# UserPassesTestMixin will run this
        post=self.get_object()#method of the deleteview
        if post.author==self.request.user:
            return True
        return False

def about(request):
    return render(request,'blog/about.html',{'title':'About'})