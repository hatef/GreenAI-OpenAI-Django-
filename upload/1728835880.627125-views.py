from django.shortcuts import render
from home.models import Person

# Create your views here.
def index(request):
    p = Person.objects.all()
    context = {"persons":p}
    return render(request,"home/index.html",context)

def detail(request, person_id):
    pass