from django.shortcuts import render, redirect
from employee_app.models import *
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

def register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        user_exists = AuthUserModel.objects.filter(username=username).exists()
        
        if user_exists:
            messages.warning(request, 'User already exists.')
            return redirect('register_page')
        
        if password == confirm_password:
            AuthUserModel.objects.create_user(
                username=username,
                password=password,
                email=email,
                user_role = 'Admin',
            )
            messages.success(request, 'Account Successfully created.')
            return redirect('login_page')
        else:
            messages.warning(request, 'Both password not matched.')
            return redirect('register_page')
    
    return render(request, 'register.html')

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.warning(request, 'Invalid credentials.')
            return redirect('login_page')
    
    
    return render(request, 'login.html')


def dashboard(request):
    
    return render(request, 'dashboard.html')


def department_list(request):
    dept_data = DepartmentModel.objects.all()
    
    context = {
        'dept_data': dept_data
    }
    
    
    return render(request, 'department/department-list.html', context)

def add_department(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        DepartmentModel.objects.create(
            name = name,
            description = description
        )
        return redirect('department_list')
    
    return render(request, 'department/add-department.html')


def edit_department(request, dept_id):
    dept = DepartmentModel.objects.get(id = dept_id)
    print("dept: ", dept)
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        dept.name = name
        dept.description = description
        dept.save()
        
        return redirect('department_list')
    
    context = {
        'dept':dept
    }
    
    return render(request, 'department/edit-department.html',context)


def delete_department(request, dept_id):
    DepartmentModel.objects.get(id = dept_id).delete()
    return redirect('department_list')


#--------------Employee Section
def employee_list(request):
    employee_data = EmployeeModel.objects.all()
    
    context = {
        'employee_data': employee_data,
    }
    
    
    return render(request, 'employee/employee-list.html', context)


def add_employee(request):
    dept_data = DepartmentModel.objects.all()
    current_user = request.user
    if request.method == 'POST':
        name = request.POST.get('name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        designation = request.POST.get('designation')
        department = request.POST.get('department')
        image = request.FILES.get('image')
        
        user_exists = AuthUserModel.objects.filter(username=username).exists()
        user_dept = DepartmentModel.objects.get(id = department)
        
        if user_exists:
            messages.warning(request, 'User already exists.')
            return redirect('add_employee')
        
        user = AuthUserModel.objects.create_user(
            username=username,
            password='1234',
            email=email,
            user_role = 'Employee',
        )
        
        if user:
            EmployeeModel.objects.create(
                emp_user=user,
                name = name,
                designation = designation, 
                image =image,
                created_by = current_user,
                department = user_dept
            )
            return redirect('employee_list')
    
    context = {
        'dept_data': dept_data,
    }
    
    return render(request, 'employee/add-employee.html',context)


def edit_employee(request, emp_id):
    dept_data = DepartmentModel.objects.all()
    employee_data = EmployeeModel.objects.get(id = emp_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        designation = request.POST.get('designation')
        department = request.POST.get('department')
        image = request.FILES.get('image')
        
        user_dept = DepartmentModel.objects.get(id = department)
        
        employee_data.name = name
        employee_data.designation = designation
        employee_data.department = user_dept
        if image:
            employee_data.image = image
            
        employee_data.save()
        return redirect('employee_list')
        
    context = {
        'dept_data': dept_data,
        'employee_data': employee_data
    }
    
    return render(request, 'employee/edit-employee.html',context)

def delete_employee(request, emp_id):
    EmployeeModel.objects.get(id = emp_id).delete()
    return redirect('employee_list')