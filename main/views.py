from re import search

from pyexpat.errors import messages

from main.models import *
from django.shortcuts import render

def index(request):
    correct = None
    incorrects = None
    message = None

    search = request.GET.get("search")
    if search:
        word = search.lower()

        correct_obj = Correct.objects.filter(word=word).first()
        if correct_obj:
            correct = correct_obj
            incorrects = correct.incorrect_set.all()
        else:
            incorrect_obj = Incorrect.objects.filter(word=word).first()
            if incorrect_obj:
                correct = incorrect_obj.correct
                incorrects = correct.incorrect_set.all()
            else:
                if 'x' not in word and 'h' not in word:
                    message = "So'zda x yoki h mavjud emas!!"
                else:
                    message = "Ro'yhatda mavjud emas!"

    context = {
        'correct': correct,
        'incorrects': incorrects,
        'message': message
    }

    return render(request, 'index.html', context)
