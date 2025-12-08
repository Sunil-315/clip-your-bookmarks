from django.urls import path
from .views import (
    BookmarkListView,
    BookmarkDetailView,
    BookmarkCreateView,
    BookmarkUpdateView,
    BookmarkDeleteView,
)

urlpatterns = [
    path('', BookmarkListView.as_view(), name='bookmark-list'),
    path('<int:pk>/', BookmarkDetailView.as_view(), name='bookmark-detail'),
    path('create/', BookmarkCreateView.as_view(), name='bookmark-create'),
    path('<int:pk>/update/', BookmarkUpdateView.as_view(), name='bookmark-update'),
    path('<int:pk>/delete/', BookmarkDeleteView.as_view(), name='bookmark-delete'),
    
]
