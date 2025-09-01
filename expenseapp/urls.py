from django.urls import path
from .views import ExpenseIncomeView,UserRegisterView
urlpatterns = [
    path('expenses/',ExpenseIncomeView.as_view()),
    path('register/',UserRegisterView.as_view()),
    # path('expenses/<int:id>',ExpenseDetailView.as_view())
]
