from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=200, required=True)
    email = forms.EmailField(required=True)
    message = forms.CharField(widget=forms.Textarea, required=True)

    def clean_message(self):
        msg = self.cleaned_data.get("message", "")
        # Basic sanity: prevent empty/whitespace-only
        if not msg.strip():
            raise forms.ValidationError("Please enter a message.")
        return msg
