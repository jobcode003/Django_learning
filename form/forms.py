from django import forms

class TextPredictionForm(forms.Form):
    text = forms.CharField(
        label="Enter text",
        widget=forms.Textarea(attrs={"rows":4, "cols":40})
    )
