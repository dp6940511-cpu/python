from django.shortcuts import render
from mircal.models import Miracl

def h_page(request):
    if request.method == 'POST':
        name = request.POST['name']
        sub1 = request.POST['sub1']
        sub2 = request.POST['sub2']
        sub3 = request.POST['sub3']
        sub4 = request.POST['sub4']
        sub5 = request.POST['sub5']

        # total=sub1+sub2+sub3+sub4+sub5


        data = Miracl(name=name, sub1=sub1, sub2=sub2, sub3=sub3, sub4=sub4, sub5=sub5)
        data.save()
        print("Data saved successfully...")
    return render(request, 'home1.html')

# Create your views here.
