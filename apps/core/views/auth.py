from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponse
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe
from django.views.generic.edit import FormView

from .base import BaseView


class UtilitiesLoginView(LoginView, BaseView, FormView):
    """Log in view."""
    color = "var(--bs-success)"
    http_method_names = ("get", "post")
    template_name = "login.html"
    title = "Log in"

    def get_success_url(self):
        # Add message upon successful log in.
        messages.success(self.request, message="You have been logged in.")

        # Return to the page that required log in, if any (and safe).
        redirect_url = self.get_redirect_url()
        if redirect_url:
            return redirect_url

        # Redirect staff to page to add data.
        user = self.request.user
        if user.is_staff:
            return reverse("add")

        return reverse("home")

class UtilitiesLogoutView(LogoutView):
    """Log out view."""
    template_name = "login.html"
    title = "Log in"

    def get_success_url(self):
        # Add message upon successful log out.
        messages.success(self.request, message="You have been logged out.")
        return super().get_success_url()

@never_cache
@require_safe
def datasette_auth(request):
    """Whether user may access Datasette."""
    if request.user.is_authenticated:
        return HttpResponse(status=204)
    return HttpResponse(status=401)
