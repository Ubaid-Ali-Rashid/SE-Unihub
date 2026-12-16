from django import forms
from .models import Answer, Question


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["title"]
        labels = {"title": "Your Question"}
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "e.g. Where do I submit my hostel clearance form?"}
            )
        }


class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ["body"]
        labels = {"body": "Your Answer"}
        widgets = {
            "body": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Write a helpful answer for freshers..."}
            )
        }
