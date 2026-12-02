from django import forms
class ContactForm(forms.Form):
    name = forms.CharField(label='Ваше имя', max_length=100)
    email = forms.EmailField(label='Электронная почта')
    text = forms.CharField(label='Сообщение', max_length=3000, widget=forms.Textarea(attrs={'rows': 5}))
