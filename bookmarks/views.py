from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Bookmark


# List all bookmarks
class BookmarkListView(LoginRequiredMixin, ListView):
    model = Bookmark
    template_name = 'bookmarks/bookmark_list.html'
    context_object_name = 'bookmarks'
    ordering = ['-created_at']
    paginate_by = 10
    login_url = '/accounts/login/'
    
    def get_queryset(self):
        """Filter bookmarks to show only current user's bookmarks"""
        return Bookmark.objects.filter(user=self.request.user).order_by('-created_at')


# Display a single bookmark
class BookmarkDetailView(LoginRequiredMixin, DetailView):
    model = Bookmark
    template_name = 'bookmarks/bookmark_detail.html'
    context_object_name = 'bookmark'
    login_url = '/accounts/login/'
    
    def get_queryset(self):
        """Filter to show only current user's bookmarks"""
        return Bookmark.objects.filter(user=self.request.user)


# Create a new bookmark
class BookmarkCreateView(LoginRequiredMixin, CreateView):
    model = Bookmark
    template_name = 'bookmarks/bookmark_form.html'
    fields = ['url', 'title', 'category']
    success_url = reverse_lazy('bookmark-list')
    login_url = '/accounts/login/'
    
    def form_valid(self, form):
        """Automatically assign the current user to the bookmark"""
        form.instance.user = self.request.user
        return super().form_valid(form)


# Update an existing bookmark
class BookmarkUpdateView(LoginRequiredMixin, UpdateView):
    model = Bookmark
    template_name = 'bookmarks/bookmark_form.html'
    fields = ['url', 'title', 'category']
    success_url = reverse_lazy('bookmark-list')
    login_url = '/accounts/login/'
    
    def get_queryset(self):
        """Allow users to update only their own bookmarks"""
        return Bookmark.objects.filter(user=self.request.user)


# Delete a bookmark
class BookmarkDeleteView(LoginRequiredMixin, DeleteView):
    model = Bookmark
    template_name = 'bookmarks/bookmark_confirm_delete.html'
    success_url = reverse_lazy('bookmark-list')
    login_url = '/accounts/login/'
    
    def get_queryset(self):
        """Allow users to delete only their own bookmarks"""
        return Bookmark.objects.filter(user=self.request.user)
