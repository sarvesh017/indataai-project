from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    """
    ModelForm automatically creates form fields
    from the ContactMessage model.
    """
    class Meta:
        model = ContactMessage  # Which model to use
        fields = ['name', 'email', 'phone', 'subject', 'message']  # Which fields to show

        # widgets = customize how each field looks in HTML
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Email Address'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone Number (optional)'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Write your message here...'
            }),
        }