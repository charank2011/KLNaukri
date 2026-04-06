from django.shortcuts import render
from .models import *
# from DjangoProjects.KLNaukri.employerapp.models import Employerdetails


# Create your views here.
def employerapphomepage(request):
    return render(request,'employerapp/employerhomepage.html')
def crudfunction(request):
    return render(request,'employerapp/crud.html')
def crud_insert(request):
    if request.method == 'POST':
        empid = request.POST.get('empid')
        empname = request.POST.get('empname')
        emplocation = request.POST.get('emploc')
        empphone = request.POST.get('empphone')
        empemail = request.POST.get('empemail')
        print(empid)
        print(empname)
        print(emplocation)
        print(empphone)
        print(empemail)
        # redirect(crudfunction)



        add = Employerdetails(
            empid = empid,
            empname = empname,
            emploc=emplocation,
            empphone=empphone,
            empemail=empemail
        )
        add.save()
    return render(request,'employerapp/crud.html')
def read_employer(request):
    employees = Employerdetails.objects.all()
    selected_emp = None
    if request.method == 'POST':
        read_emid = request.POST.get('read_emid')
        selected_emp = Employerdetails.objects.get(read_emid=read_emid)
        selected_emp = Employerdetails.ojects.filter(read_emid=read_emid).first()
    context ={
        'employees': employees,
        'selected_emp': selected_emp
    }
    return render(request,'employerapp/crud.html')

