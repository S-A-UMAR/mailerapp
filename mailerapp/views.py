from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.contrib import messages

def sender(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')


        if User.objects.filter(username=username).exists():
           messages.error(request, 'Username already exists.')
           return redirect('sender')


        if User.objects.filter(email=email).exists():
           messages.error(request, 'Email already exists.')
           return redirect('sender')
        
  
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'DETAILS RECEIVED')
        return redirect('sender')
    
    return render(request, "sender.html")