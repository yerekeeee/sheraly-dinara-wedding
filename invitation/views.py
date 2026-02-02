from django.shortcuts import render, redirect
from .models import Guest

def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        spouse = request.POST.get('spouse')
        attendance = request.POST.get('attendance')

        # Деректерді сақтау
        Guest.objects.create(name=name, spouse=spouse, attendance=attendance)

        # САҚТАЛҒАН СОҢ success БЕТІНЕ ЛАҚТЫРАМЫЗ
        return redirect('success')

    return render(request, 'index.html')

# ЖАҢА ФУНКЦИЯ
def success(request):
    return render(request, 'success.html')


def guest_list(request):
    # "Иә, келемін" дегендерді сүзіп алу
    kelietinder = Guest.objects.filter(attendance='ia').order_by('-created_at')

    # "Келе алмаймын" дегендерді сүзіп алу
    kelmeitinder = Guest.objects.filter(attendance='joq').order_by('-created_at')

    # Санын есептеу
    total_kelietin = kelietinder.count()
    total_kelmeitin = kelmeitinder.count()

    context = {
        'kelietinder': kelietinder,
        'kelmeitinder': kelmeitinder,
        'count_ia': total_kelietin,
        'count_joq': total_kelmeitin,
    }

    return render(request, 'guests.html', context)