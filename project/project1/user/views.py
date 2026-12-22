from django.shortcuts import render
from user.models import User

def home(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']

        data = User(name=name, email=email)
        data.save()
        print("Data saved successfully...")
    return render(request, 'home.html')

# Create your views here.
