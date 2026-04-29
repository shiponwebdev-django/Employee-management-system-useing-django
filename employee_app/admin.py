from django.contrib import admin
from employee_app.models import *

admin.site.register([AuthUserModel, EmployeeModel, DepartmentModel, SalaryModel])