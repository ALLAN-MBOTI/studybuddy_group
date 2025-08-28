from django.shortcuts import render
from .models import Flashcard
from .huggingface import get_answer  # Your helper file


def index(request):
    if request.method == "POST":
        context_text = request.POST.get("context")
        question_text = request.POST.get("question")
        answer = get_answer(context_text, question_text)['answer']

        flashcard = Flashcard.objects.create(
            question=question_text, answer=answer)
        return render(request, "flashcards/index.html", {"flashcard": flashcard})

    return render(request, "flashcards/index.html")
