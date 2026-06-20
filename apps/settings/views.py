from django.shortcuts import render
from apps.settings.models import MainScreen, AboutUs, HowToOrder, Contacts

def home(request):
    main_screen = MainScreen.objects.latest('id') if MainScreen.objects.exists() else None
    about_us = AboutUs.objects.latest('id') if AboutUs.objects.exists() else None
    steps = HowToOrder.objects.all()
    contacts = Contacts.objects.latest('id') if Contacts.objects.exists() else None

    context = {
        'main_screen': main_screen,
        'about_us': about_us,
        'steps': steps,
        'contacts': contacts,
    }
    return render(request, 'index.html', context)