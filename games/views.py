from random import randrange
from django import forms
from django.shortcuts import render
from .guess_author import QUESTIONS, check_answer
class AnswerForm(forms.Form):
    answer = forms.CharField(label='Фамилия драматурга', max_length=100)
def quiz(request):
    idx = request.session.get('quiz_idx')
    if not isinstance(idx, int) or not 0 <= idx < len(QUESTIONS): idx = randrange(len(QUESTIONS))
    title, author = QUESTIONS[idx]
    form = AnswerForm(request.POST or None)
    result = ''
    if request.method == 'POST' and form.is_valid():
        if check_answer(form.cleaned_data['answer'], author):
            result = f'Верно! «{title}» — {author}. Следующий вопрос:'
            idx = (idx + 1) % len(QUESTIONS)
            title, author = QUESTIONS[idx]
            form = AnswerForm()
        else: result = 'Попробуйте ещё раз. Первая буква: ' + author[0]
    request.session['quiz_idx'] = idx
    return render(request, 'form.html', {'title': 'Кто написал пьесу?', 'subtitle': f'Вспомните автора пьесы «{title}».', 'form': form, 'result': result, 'button': 'Проверить ответ'})
