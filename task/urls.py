from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('taskmanage/', views.taskmanage,name="taskmanage"),
    path('addtask/',views.addtask,name="addtask"),
    path('listtask/',views.listtask,name="listtask"),
    path('toggletask/<int:id>/', views.toggletask, name="toggletask"),
    path('edittask/<int:id>/', views.edittask, name="edittask"),
    path('deletetask/<int:id>/', views.deletetask, name="deletetask")

]
