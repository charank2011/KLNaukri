from django.shortcuts import render, redirect

from .forms import *


# Create your views here.
def jobseekerapphomepage(request):
    return render(request,'jobseekerapp/jobseekerhomepage.html')
def addprofile(request):
    if request.method == 'POST':
        form = JobSeekerProfilesForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('profilelist')
    else:
        form = JobSeekerProfilesForm()
    return render(request,'jobseekerapp/addprofile.html',{'form':form})

def profilelist(request):
    profiles = Profile.objects.all()
    return render(request,'jobseekerapp/profilelist.html',{'profiles':profiles})

