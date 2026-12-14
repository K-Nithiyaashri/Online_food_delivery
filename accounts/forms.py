from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import CustomerProfile


class CustomerRegistrationForm(UserCreationForm):

    email = forms.EmailField()
    phone = forms.CharField(max_length=15)
    address = forms.CharField(widget=forms.Textarea)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'phone',
            'address',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit=commit)

        if commit:
            CustomerProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                address=self.cleaned_data['address']
            )

        return user