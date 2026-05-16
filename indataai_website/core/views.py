from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Testimonial, Portfolio
from .forms import ContactForm


def home(request):
    """
    Home page view.
    - Fetches services, testimonials, portfolio from database
    - Sends them to home.html as 'context'
    """
    services = Service.objects.all()           # SELECT * FROM core_service
    testimonials = Testimonial.objects.all()
    portfolio = Portfolio.objects.all()[:3]    # Only first 3 items
    return render(request, 'core/home.html', {
        'services': services,
        'testimonials': testimonials,
        'portfolio': portfolio,
    })


def about(request):
    """About page — no database needed, just renders the template."""
    return render(request, 'core/about.html')


def services(request):
    """Services page — fetches all services from database."""
    all_services = Service.objects.all()
    return render(request, 'core/services.html', {'services': all_services})


def portfolio(request):
    """Portfolio page — fetches all portfolio items."""
    all_portfolio = Portfolio.objects.all()
    return render(request, 'core/portfolio.html', {'portfolio': all_portfolio})


def contact(request):
    """
    Contact page.
    GET request  → show empty form
    POST request → validate form → save to DB → show success message
    """
    if request.method == 'POST':
        form = ContactForm(request.POST)   # Fill form with submitted data
        if form.is_valid():
            form.save()                    # Save to ContactMessage table
            messages.success(request,
                '✅ Thank you! Your message has been received. We will contact you shortly.')
            return redirect('contact')     # Redirect to clear the form
        else:
            messages.error(request, '❌ Please fix the errors and try again.')
    else:
        form = ContactForm()               # Empty form for GET request

    return render(request, 'core/contact.html', {'form': form})