from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import AnswerForm, QuestionForm
from .models import Event, Question, Society


def societies_events(request):
    now = timezone.now()
    societies = Society.objects.prefetch_related("events").all()
    upcoming_events = (
        Event.objects.select_related("society", "location")
        .filter(starts_at__gte=now)
        .order_by("starts_at")
    )

    return render(
        request,
        "community/societies_events.html",
        {
            "societies": societies,
            "upcoming_events": upcoming_events,
        },
    )


def qa_list(request):
    questions = (
        Question.objects.select_related("user")
        .annotate(
            approved_count=Count("answers", filter=Q(answers__is_approved=True))
        )
        .all()
    )

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.user = request.user
            question.save()
            messages.success(request, "Your question has been posted!")
            return redirect("qa_detail", pk=question.pk)
    else:
        form = QuestionForm()

    return render(
        request,
        "community/qa_list.html",
        {
            "questions": questions,
            "form": form,
        },
    )


def qa_detail(request, pk):
    question = get_object_or_404(Question.objects.select_related("user"), pk=pk)
    approved_answers = question.answers.select_related("user").filter(is_approved=True)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        form = AnswerForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.question = question
            answer.user = request.user
            answer.is_approved = False
            answer.save()
            messages.info(
                request,
                "Thank you! Your answer has been submitted and will appear once approved by staff.",
            )
            return redirect("qa_detail", pk=question.pk)
    else:
        form = AnswerForm()

    return render(
        request,
        "community/qa_detail.html",
        {
            "question": question,
            "approved_answers": approved_answers,
            "form": form,
        },
    )
