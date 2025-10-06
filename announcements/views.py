from django.shortcuts import render, get_object_or_404
from .models import announcement

# Create your views here.
def home(request):
    ctx = {"title": "Home"}
    return render(request, 'home.html', ctx)

def about(request):
    return render(request, 'about.html')

def announce_list(request):
    announcements = announcement.objects.all()
    context = {
        'announcements': announcements,
        'title': 'Announcements',
    }
    return render(request, 'announce_list.html', context)

def announce_detail(request, id):
    _announcement = get_object_or_404(announcement,id=id)    
    return render(request, 'announce_detail.html', {'announcement': _announcement})