from . import views
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('',views.home, name='home'),
    path('projects/', views.all_projects, name='all_projects'),
    path("about/", views.about, name="about"),
    path("services/", views.services_page, name="services"),
    path("contact/", views.contact_page, name="contact"),
    path("brands/4tech-events/", views.brand_4tech_events, name="brand_4tech_events"),
    path("brands/4tech-creatives/", views.brand_4tech_creatives, name="brand_4tech_creatives"),
    path("newsletter/", views.newsletter, name="newsletter"),

]
