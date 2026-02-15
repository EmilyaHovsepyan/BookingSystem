from django.urls import path
from .views import CourtDetails, AjaxCourt, AjaxBookCourt

urlpatterns = [
    path('<int:idd>/', CourtDetails),
    path('ajax/Court/', AjaxCourt),
    path('ajax/BookCourt/', AjaxBookCourt)
]