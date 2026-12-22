from django.shortcuts import render,redirect
from form.models import Form

def form_data(req):
    if req.method == 'POST':
        name=req.POST['name']
        email=req.POST['email']
        contact=req.POST['contact']
        password=req.POST['password']
        gender=req.POST['gender']
        country=req.POST['country']
        state=req.POST['state']
        city=req.POST['city']

        data=Form(name=name, email=email, contact=contact, password=password, gender=gender, country=country, state=state, city=city)
        data.save()
        print("data saved successfully...")
        return redirect('/data/')
    return render(req,'home.html')


def showdata(req):
    data=Form.objects.all()
    return render(req,'data.html',{'data':data})

def delete(req,id):
    data=Form.objects.get(id=id)
    data.delete()
    return redirect('/data/')

def edit(req,id):
    data=Form.objects.get(id=id)

    if req.method == 'POST':
        data.name=req.POST['name']
        data.email=req.POST['email']
        data.contact=req.POST['contact']
        data.password=req.POST['password']
        data.gender=req.POST['gender']
        data.country=req.POST['country']
        data.state=req.POST['state']
        data.city=req.POST['city']
        data.save()
        return redirect('/data/')
    return render(req,'edit.html',{'data':data})

def login(req):
    if req.method == 'POST':
        email=req.POST['email']
        password=req.POST['password']

        try:
            user=Form.objects.get(email=email,password=password)
            req.session['user_id']=user.id
            req.session['name']=user.name
            return redirect('/data/')
        except Form.DoesNotExist:
            return render(req, 'login.html', {'msg' : 'Invalide email and password'})
    return render(req, 'login.html')

def logout(req):
    req.session.flush()
    return redirect('/login')

def register(req):
    user_id=req.session.get('user_id')

    if not user_id:
        return redirect('/login/')
    user=Form.objects.get(id=user_id)
    return render(req, 'register.html', {'user' : user})