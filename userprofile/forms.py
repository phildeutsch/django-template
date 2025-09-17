import base64
import os
from io import BytesIO

from django import forms
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

from userprofile.models import UserProfile

class FlagsForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['receive_updates'] 

        widgets = {
            'receive_updates': forms.CheckboxInput(attrs={
                'class': 'form-check-input flex-shrink-0',
                'onchange': 'this.form.submit()'
            })
        }

class BasicInfoForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = []  # Empty for now, add field names as needed
