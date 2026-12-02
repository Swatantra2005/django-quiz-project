from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Choice, Course, Question, Submission


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, "onlinecourse/course_details_bootstrap.html", {"course": course})


@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method != "POST":
        return redirect("course_details", course_id=course.id)

    questions = Question.objects.filter(lesson__course=course).prefetch_related("choices")
    answers = {}
    score = 0
    total = questions.count()

    for question in questions:
        selected_id = request.POST.get(f"question_{question.id}")
        if selected_id:
            choice = Choice.objects.filter(pk=selected_id, question=question).first()
            if choice:
                answers[str(question.id)] = {
                    "choice_id": choice.id,
                    "choice_text": choice.text,
                    "correct": choice.is_correct,
                }
                if choice.is_correct:
                    score += 1

    attempt = Submission.objects.create(
        user=request.user,
        course=course,
        answers=answers,
        score=score,
        total_questions=total,
    )
    return redirect("show_exam_result", submission_id=attempt.id)


@login_required
def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id, user=request.user)
    return render(request, "onlinecourse/exam_result.html", {"submission": submission})
