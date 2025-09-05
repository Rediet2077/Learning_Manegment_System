from django.shortcuts import render
from .models import Course

def home(request):
    all=Course.objects.all()
    context={"Course":Course}
    return render(request, 'home.html',context=context)
