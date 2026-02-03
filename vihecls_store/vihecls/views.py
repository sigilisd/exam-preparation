from django.shortcuts import render, redirect
from .forms import BoatForm
from .models import Boat

# Create your views here.
def create_boat(request):
    if request.method == 'POST':
        form = BoatForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_boat')
    else:
        form = BoatForm()
    return render(request, 'listing.html', {'form': form})