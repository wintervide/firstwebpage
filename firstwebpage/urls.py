from django.contrib import admin
from django.urls import path
from flatpages import views  # подключаем наше приложение

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', views.home, name='home'),  # вот эта строка делает страницу /hello/
]
