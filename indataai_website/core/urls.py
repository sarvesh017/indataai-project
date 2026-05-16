from django.urls import path
from . import views

# URL patterns for the core app
# path('URL/', view_function, name='url_name')
urlpatterns = [
    path('',           views.home,      name='home'),       # http://localhost:8000/
    path('about/',     views.about,     name='about'),      # http://localhost:8000/about/
    path('services/',  views.services,  name='services'),   # http://localhost:8000/services/
    path('portfolio/', views.portfolio, name='portfolio'),  # http://localhost:8000/portfolio/
    path('contact/',   views.contact,   name='contact'),    # http://localhost:8000/contact/
]