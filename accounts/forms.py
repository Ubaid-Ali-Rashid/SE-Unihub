from datetime import date

from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from campus.models import Department

from .models import User


class SignUpForm(UserCreationForm):
    """Student registration. The role is always 'student' - staff are made in admin."""

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField()
    department = forms.ModelChoiceField(
        queryset=Department.objects.all(), required=False, empty_label="Select your department"
    )
    batch_year = forms.IntegerField(
        required=False, min_value=2000, max_value=date.today().year + 1,
        label="Batch year", help_text="Year you joined, e.g. 2026",
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "username", "first_name", "last_name", "email",
            "department", "batch_year", "password1", "password2",
        )

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = "student"
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    LOGIN_AS_CHOICES = [
        ("student", "Student Login"),
        ("admin", "Admin / Staff Login"),
    ]

    login_as = forms.ChoiceField(
        choices=LOGIN_AS_CHOICES,
        initial="student",
        widget=forms.RadioSelect,
        label="Log in as",
    )
    username = forms.CharField(
        label="Username or email",
        widget=forms.TextInput(attrs={"autofocus": True}),
    )

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        selected_mode = self.cleaned_data.get("login_as", "student")
        is_admin_user = user.is_staff or user.role in ("staff", "admin")

        if selected_mode == "admin" and not is_admin_user:
            raise forms.ValidationError(
                "This account does not have Admin or Staff access. Please select 'Student Login'.",
                code="not_admin",
            )
        if selected_mode == "student" and is_admin_user:
            raise forms.ValidationError(
                "This is an Admin/Staff account. Please select 'Admin / Staff Login' above.",
                code="is_admin",
            )