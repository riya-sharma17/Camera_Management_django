from django.shortcuts import render, redirect
from .models import Video

def home(request):
    videos = Video.objects.all().order_by('-uploaded_at')
    return render(request, 'home.html', {'videos': videos})


def upload_video(request):
    if request.method == 'POST':
        video_file = request.FILES.get('video_file')

        if video_file:
            Video.objects.create(video_file=video_file)

        return redirect('home')

    return redirect('home')


def delete_video(request, id):
    video = Video.objects.get(id=id)
    video.delete()
    return redirect('home')
