from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from .models import notes
def home(request): 
    if not request.user.is_authenticated:
        return redirect('login')
    data=notes.objects.filter(user=request.user)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        notes.objects.create(
            user=request.user,
            title=title,
            content=content,
        )
        return redirect('home')

    
    return render(request,'index.html',{'data':data})

def register_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('passwd')
        User.objects.create_user(username=a,password=b)
        return redirect('login_page')
    return render(request,'register.html')

def login_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('passwd')
        c=authenticate(username=a,password=b)
        if c:
            login(request,c)
            return redirect('home')
        else:
             return redirect('register_page')
    return render (request, 'login.html')

def delete_note(request,id):
    a = notes.objects.get(id=id, user=request.user)
    a.delete()
    return redirect('home')
def update_note(request, id):
    note = notes.objects.get(id=id, user=request.user)

    if request.method == 'POST':
        note.title = request.POST.get('title')
        note.content = request.POST.get('content')
        note.save()

        return redirect('home')

    return render(request, 'update.html', {'note': note})