from django.urls import path
from employee_app.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', login_page, name='login_page'),
    path('register/',register_page, name='register_page'),
    path('dashboard/', dashboard, name='dashboard'),
    path('department-list/',department_list, name='department_list'),
    path('add-department/',add_department, name='add_department'),
    path('edit-department/<int:dept_id>/',edit_department, name='edit_department'),
    path('delete-department/<int:dept_id>/',delete_department, name='delete_department'),
    
    path('employee-list/',employee_list, name='employee_list'),
    path('add-employee/',add_employee, name='add_employee'),
    path('edit-employee/<int:emp_id>/',edit_employee, name='edit_employee'),
    path('delete-employee/<int:emp_id>/',delete_employee, name='delete_employee'),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
