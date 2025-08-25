from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .form import RegistrationForm
from django.contrib.auth.decorators import login_required
from .form import FinanceForm
from .models import Finance
import json
import numpy as np
from sklearn.linear_model import LinearRegression
from django.db import connection


# Create your views here.

def register_view(request):
    if request.method == "POST":
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=RegistrationForm()
    return render(request, "testapp/register.html",{"form":form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, "testapp/login.html", {"form": form})
   

def logout_view(request):
    logout(request)
    return redirect('login')

# @login_required
# def home_view(request):
#     return render(request, "testapp/home.html")



# # Finance logic
# def add_finance(request):
#     if request.method == "POST":
#         form = FinanceForm(request.POST)
#         if form.is_valid():
#             finance = form.save()
#             return redirect("finance_charts", pk=finance.id)  # go to charts page
#     else:
#         form = FinanceForm()
#     return render(request, "finance.html", {"form": form})


# def finance_charts(request, pk):
#     finance = Finance.objects.get(pk=pk)

#     expenses = {
#         "Rent": finance.rent,
#         "Grocery": finance.grocery,
#         "Shopping": finance.shopping,
#         "Traveling": finance.traveling,
#         "Light Bill": finance.light_bill,
#         "Others": finance.others,
#     }

#     # Send income and expenses to template
#     context = {
#         "income": finance.income,
#         "expenses": json.dumps(expenses),  # for chart.js
#         "total_expenses": sum(expenses.values()),
#     }
#     return render(request, "finance_charts.html", context)



@login_required
def home(request):
    if request.method == "POST":
        form = FinanceForm(request.POST)
        if form.is_valid():
            finance = form.save()
            return redirect("finance_charts", pk=finance.pk)  # redirect to charts page
    else:
        form = FinanceForm()

    return render(request, "testapp/home.html", {"form": form})


# def finance_charts(request, pk):
#     finance = get_object_or_404(Finance, pk=pk)
    
#     # Prepare expenses as a list of dicts for Chart.js
#     expenses_dict = {
#         "Rent": float(finance.rent or 0),
#         "Grocery": float(finance.grocery or 0),
#         "Shopping": float(finance.shopping or 0),
#         "Traveling": float(finance.traveling or 0),
#         "Light Bill": float(finance.light_bill or 0),
#         "Others": float(finance.others or 0),
#     }

#     total_expenses = sum(expenses_dict.values())

#     # Convert to list of dicts for template (JS)
#     expenses_list = [{"category": k, "amount": v} for k, v in expenses_dict.items()]

#     return render(request, "testapp/financechart.html", {
#         "finance": finance,
#         "income": float(finance.income or 0),
#         "expenses": json.dumps(expenses_list),  # ✅ JSON safe for JS
#         "total_expenses": total_expenses,
#         "remaining": float(finance.income or 0) - total_expenses
#     })


def finance_charts(request, pk):
    finance = get_object_or_404(Finance, pk=pk)

    # Prepare expenses dictionary
    expenses = {
        "Rent": float(finance.rent or 0),
        "Grocery": float(finance.grocery or 0),
        "Shopping": float(finance.shopping or 0),
        "Traveling": float(finance.traveling or 0),
        "Light Bill": float(finance.light_bill or 0),
        "Others": float(finance.others or 0),
    }

    total_expenses = sum(expenses.values())
    predicted_expense = total_expenses * 1.05  # example prediction
    saving_goal = float(finance.income or 0) - total_expenses

    # Close DB connection to prevent max clients error
    connection.close()

    # Render template with data
    return render(request, "testapp/financechart.html", {
        "finance": finance,
        "income": float(finance.income or 0),
        "expenses": json.dumps(expenses),  # JSON string safe for JS
        "total_expenses": total_expenses,
        "predicted_expense": predicted_expense,
        "saving_goal": saving_goal
    })