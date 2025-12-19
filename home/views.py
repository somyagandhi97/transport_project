from django.shortcuts import render, HttpResponse
from home.models import Contact

def home_page(request):
    return render(request, 'home.html')

def login_page(request):
    return render(request, 'login.html')

def singin_page(request):
    return render(request, 'singin.html')

def home(request):
    # Fixed: Ensure homemain.html exists or use home.html
    return render(request, 'home.html') 

from django.shortcuts import render
from home.models import Contact

def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message')
        )
        return render(request, 'contact.html', {'success': True})

    return render(request, 'contact.html')

def Quote(request):
    return render(request, 'Quote.html')