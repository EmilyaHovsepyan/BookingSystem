from django.urls import path
from .views import RegisterPage, CheckUsernameExists, SignInPage, SignInUsernameExists

app_name = 'myapp'

urlpatterns = [

    path('register/', RegisterPage, name='RegisterPage1'),
    path('signin/', SignInPage, name='SignInPage1'),
    path('ajax/CheckUsernameExists/', CheckUsernameExists,name='CheckUsernameValid'),
    path('ajax/SignInUsernameExists/', SignInUsernameExists),
]