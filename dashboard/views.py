from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import DashboardStats, ChartData, TableData
import json
from datetime import date

@login_required
def dashboard(request):
    # Sample dashboard stats
    stats = [
        {'title': 'Earnings (Monthly)', 'value': '$40,000', 'icon': 'fas fa-calendar', 'color': 'primary'},
        {'title': 'Earnings (Annual)', 'value': '$215,000', 'icon': 'fas fa-dollar-sign', 'color': 'success'},
        {'title': 'Tasks', 'value': '18', 'icon': 'fas fa-clipboard-list', 'color': 'info'},
        {'title': 'Pending Requests', 'value': '18', 'icon': 'fas fa-comments', 'color': 'warning'},
    ]
    
    # Sample chart data
    chart_data = {
        'area_chart': {
            'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
            'data': [0, 10000, 5000, 15000, 10000, 20000, 15000, 25000, 20000, 30000, 25000, 40000]
        }
    }
    
    context = {
        'stats': stats,
        'chart_data': json.dumps(chart_data)
    }
    return render(request, 'index.html', context)

def blank(request):
    return render(request, 'blank.html')

def buttons(request):
    return render(request, 'buttons.html')

def cards(request):
    return render(request, 'cards.html')

def charts(request):
    # Sample chart data for charts page
    chart_data = {
        'area_chart': {
            'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
            'data': [0, 10000, 5000, 15000, 10000, 20000, 15000, 25000, 20000, 30000, 25000, 40000]
        },
        'bar_chart': {
            'labels': ['January', 'February', 'March', 'April', 'May', 'June'],
            'data': [4215, 5312, 6251, 7841, 9821, 14984]
        },
        'pie_chart': {
            'labels': ['Direct', 'Referral', 'Social'],
            'data': [55, 30, 15]
        }
    }
    context = {
        'chart_data': json.dumps(chart_data)
    }
    return render(request, 'charts.html', context)

def tables(request):
    # Sample table data
    employees = [
        {'name': 'Tiger Nixon', 'position': 'System Architect', 'office': 'Edinburgh', 'age': 61, 'start_date': '2011/04/25', 'salary': '$320,800'},
        {'name': 'Garrett Winters', 'position': 'Accountant', 'office': 'Tokyo', 'age': 63, 'start_date': '2011/07/25', 'salary': '$170,750'},
        {'name': 'Ashton Cox', 'position': 'Junior Technical Author', 'office': 'San Francisco', 'age': 66, 'start_date': '2009/01/12', 'salary': '$86,000'},
        {'name': 'Cedric Kelly', 'position': 'Senior Javascript Developer', 'office': 'Edinburgh', 'age': 22, 'start_date': '2012/03/29', 'salary': '$433,060'},
        {'name': 'Airi Satou', 'position': 'Accountant', 'office': 'Tokyo', 'age': 33, 'start_date': '2008/11/28', 'salary': '$162,700'},
        {'name': 'Brielle Williamson', 'position': 'Integration Specialist', 'office': 'New York', 'age': 61, 'start_date': '2012/12/02', 'salary': '$372,000'},
        {'name': 'Herrod Chandler', 'position': 'Sales Assistant', 'office': 'San Francisco', 'age': 59, 'start_date': '2012/08/06', 'salary': '$137,500'},
        {'name': 'Rhona Davidson', 'position': 'Integration Specialist', 'office': 'Tokyo', 'age': 55, 'start_date': '2010/10/14', 'salary': '$327,900'},
        {'name': 'Colleen Hurst', 'position': 'Javascript Developer', 'office': 'San Francisco', 'age': 39, 'start_date': '2009/09/15', 'salary': '$205,500'},
        {'name': 'Sonya Frost', 'position': 'Software Engineer', 'office': 'Edinburgh', 'age': 23, 'start_date': '2008/12/13', 'salary': '$103,600'},
    ]
    context = {
        'employees': employees
    }
    return render(request, 'tables.html', context)

def utilities_color(request):
    return render(request, 'utilities-color.html')

def utilities_border(request):
    return render(request, 'utilities-border.html')

def utilities_animation(request):
    return render(request, 'utilities-animation.html')

def utilities_other(request):
    return render(request, 'utilities-other.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        print(f"Attempting login for user: {username}")
        if user is None:
            print("Authentication failed.")
        else:
            print("Authentication successful.")
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')  # your SB Admin login template

def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('login')
def register_view(request):
    return render(request, 'register.html')

def forgot_password(request):
    return render(request, 'forgot-password.html')

def error_404(request):
    return render(request, '404.html')


