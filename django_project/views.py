from django.shortcuts import render
from bookmarks.models import Bookmark

def home(request):
    """Dashboard home page with bookmark statistics"""
    # Check if user is authenticated
    if request.user.is_authenticated:
        # Show only the current user's bookmarks
        user_bookmarks = Bookmark.objects.filter(user=request.user)
        total_bookmarks = user_bookmarks.count()
        recent_bookmarks = user_bookmarks.order_by('-created_at')[:5]
        
        # Get category counts for user's bookmarks
        categories = Bookmark.CATEGORY_CHOICES
        category_stats = []
        for category_value, category_label in categories:
            count = user_bookmarks.filter(category=category_value).count()
            category_stats.append({
                'label': category_label,
                'value': category_value,
                'count': count
            })
    else:
        # Anonymous users see empty state
        total_bookmarks = 0
        recent_bookmarks = []
        category_stats = []
    
    context = {
        'total_bookmarks': total_bookmarks,
        'recent_bookmarks': recent_bookmarks,
        'category_stats': category_stats,
    }
    return render(request, 'home.html', context)

