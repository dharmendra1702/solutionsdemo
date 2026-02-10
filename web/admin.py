from django.contrib import admin
from .models import Contact, Service, Project

admin.site.register(Service)
admin.site.register(Project)
admin.site.register(Contact)

from django.contrib import admin
from django.shortcuts import render
from django.core.mail import send_mass_mail
from .models import Newsletter


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):

    list_display = ("email",)
    actions = ["send_custom_mail"]

    def send_custom_mail(self, request, queryset):

        if "send" in request.POST:
            subject = request.POST["subject"]
            message = request.POST["message"]

            emails = queryset.values_list("email", flat=True)

            messages = []

            for email in emails:
                messages.append((subject, message, None, [email]))

            send_mass_mail(messages, fail_silently=False)

            self.message_user(request, "Mail sent successfully!")
            return

        return render(request, "admin/send_mail.html", {
            "emails": queryset
        })

    send_custom_mail.short_description = "Send Custom Mail"
