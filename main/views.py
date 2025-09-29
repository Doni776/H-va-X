from django.shortcuts import render
from main.models import *


def index_view(request):
    correct =  None
    incorrects = None
    message =  None

    word =request.GET.get('word')
    if word is not None:
        word = word.lower()
        corrects = Correct.objects.filter(word=word)
        if corrects.exists():
            correct = corrects.first()
            incorrects = Incorrect.objects.filter(correct=correct)
        else:
            incorrects = Incorrect.objects.filter(word=word)
            if incorrects.exists():
                incorrect = incorrects.first()
                correct = incorrect.correct
                incorrects = correct.incorrect_set.all()
            else:
                if 'x' not in word and 'h' not in word:
                    message = "Ushbu so'z tarkibida x yoki h mavjud emas"
                else:
                    message = "Ushbu so'z ro'yhatda yo'q"



    context = {
        'message': message,
        'word': word,
        'correct': correct,
        'incorrects': incorrects
    }

    return render(request, 'index.html', context=context)


