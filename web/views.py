from django.shortcuts import redirect, render
from .models import Service, Project
from .models import Newsletter

def home(request):
    services = Service.objects.all()[:3]
    projects = Project.objects.all()[:3]
    return render(request, "web/home.html", {
        "services": services,
        "projects": projects
    })

def all_projects(request):
    projects = Project.objects.all()

    return render(request, "web/all_projects.html", {
        "projects": projects
    })

def about(request):
    return render(request, "web/about.html")

def services_page(request):
    services = Service.objects.all()
    return render(request, "web/services.html", {"services": services})

def portfolio(request):
    projects = Project.objects.all()
    return render(request, "web/portfolio.html", {"projects": projects})

def contact_page(request):
    return render(request, "web/contact.html")

def brand_4tech_events(request):
    return render(request, "web/brand_events.html")

def brand_4tech_creatives(request):
    return render(request, "web/brand_creatives.html")

from django.core.mail import send_mail
from django.conf import settings
from .models import Contact
from django.contrib import messages

def contact(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        message = request.POST['message']

        Contact.objects.create(name=name,email=email,message=message)

        send_mail(
            subject=f"New Lead from {name}",
            message=message,
            from_email=email,
            recipient_list=[settings.EMAIL_HOST_USER],
        )

        return redirect('/#contact')

def newsletter(request):
    if request.method == "POST":
        email = request.POST.get("email")
        Newsletter.objects.get_or_create(email=email)
    return redirect("/")