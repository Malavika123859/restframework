from django.urls import path
from .views import Employeeview


urlpatterns=[
   path('employe/',Employeeview.as_view()),
   path('employe/<int:id>',Employeeview.as_view())
]