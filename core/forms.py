from django import forms
from .models import Reviews
from django.forms import DateTimeInput

class BaseBootstrapForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({"class": "form-control"})
            if isinstance(field, forms.DateField):
                field.widget.attrs.update({"type": "date"})
            elif isinstance(field, forms.FileField):
                field.widget.attrs.update({"class": "form-control-file"})

class ReviewForm(BaseBootstrapForm):
    class Meta:
        model = Reviews
        fields = ['text', 'client_name', 'rating']
        widgets = {
            "text": forms.Textarea(),
            "rating": forms.Select(),
        }