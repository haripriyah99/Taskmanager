from django.shortcuts import render,redirect,get_object_or_404
from .forms import Taskform
from .models import Task
# Create your views here.
def taskmanage(request):
    return render(request,'taskmanage.html')
def addtask(request):
   if request.method =="POST":
       form=Taskform(request.POST)
       if form.is_valid():
           form.save()
           return redirect('listtask')
   else:
       form=Taskform()
   return render(request,'addtask.html',{'form':form})

def listtask(request):
    tasks=Task.objects.all()
    return render(request,'tasklist.html',{"tasks":tasks})
def toggletask(request,id):
    task=get_object_or_404(Task,id=id)
    task.is_completed=not task.is_completed
    task.save()
    return redirect('listtask')
def edittask(request,id):
    task=get_object_or_404(Task,id=id)
    form=Taskform(request.POST or None,instance=task)
    if form.is_valid():
        form.save()
        return redirect('listtask')
    return render(request, 'taskupdate.html', {'form': form})
def deletetask(request,id):
    task=get_object_or_404(Task,id=id)
    task.delete()
    return redirect('listtask')