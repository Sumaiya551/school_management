from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def profile(request):
#     return HttpResponse("I am student profile")
def profile(request):
    user_data = {
        'name': 'Sayeed',
        "age": 16
    }
    marks = [
        {
            "id": 1,
            "subject": "Math",
            "marks": 98
        },
        {   
            "id": 2,
            "subject": "Science",
            "marks": 90
        },
        {   
            "id": 3,
            "subject": "English",
            "marks": 65
        },
        {
            "id": 4,
            "subject": "History",
            "marks": 70
        }
    ]
    return render(request, 'students/index.html', {"marks": marks, "age": 20, "Name": "Sayeed", "list": ["apple", "orange", "banana"]})


def home(request):
    return HttpResponse("I am home page")