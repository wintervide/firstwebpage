from django.shortcuts import render  # импортируем render

def home(request):
    return render(request, 'index.html')  # показываем HTML-шаблон
