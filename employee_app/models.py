from django.db import models
from django.contrib.auth.models import AbstractUser


class AuthUserModel(AbstractUser):
    ROLES = [
        ('Admin','Admin'),
        ('Employee','Employee'),
    ]
    
    user_role = models.CharField(choices=ROLES, max_length=10, null=True)
    
    def __str__(self):
        return f'{self.username}-{self.user_role}'
    
    
class DepartmentModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    description = models.TextField(null=True)
    
    def __str__(self):
        return f'{self.name}-{self.description}'
    
    
class EmployeeModel(models.Model):
    emp_user = models.OneToOneField(AuthUserModel,on_delete=models.CASCADE, related_name='employee_user', null=True)
    name = models.CharField(max_length=200, null=True)
    designation = models.CharField(max_length=200, null=True)
    department = models.ForeignKey(DepartmentModel, on_delete=models.CASCADE, related_name='employee_dept', null=True)
    image = models.ImageField(upload_to='employee_img', null=True)
    created_by = models.ForeignKey(AuthUserModel,on_delete=models.CASCADE,null=True)
    
    def __str__(self):
        return f'{self.name}'
    
class SalaryModel(models.Model):
    employee = models.ForeignKey(EmployeeModel, on_delete=models.CASCADE, related_name='employee_salary', null=True)
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    bonus_perc = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    total_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    
    def __str__(self):
        return f'{self.employee.name}'
    
