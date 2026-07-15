from django.shortcuts import render,redirect  
from django.contrib import messages
from .forms import UserRegisterForm
from django.contrib.auth.decorators import login_required
from .forms import UserUpdateForm, ProfileUpdateForm
# Create your views here.

def register(request):
    if request.method == 'POST':  #is it a POST request
        form=UserRegisterForm(request.POST) #the raw data is fed into django's built in function,creating an instance of form ,pre-filling it with POST data
        if form.is_valid():  #strict checks on data 
            form.save()
            username=form.cleaned_data.get('username')  #django converts raw data into safe standardized python types and stores it in dictionary "cleaned_data"
            messages.success(request,f'Account created for {username},You are now able to LOGIN')
            return redirect('login')
    else:    
        form=UserRegisterForm()
    return render(request,'users/register.html',{'form':form})#If the form is not valid it still it redirects the form with same data and some error msgs

@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)#passed here to know what user and profile it need to update
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        #request.FILES:additional file data coming in
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, f'Your account has been updated!')
            return redirect('profile') # Prevents Post/Redirect/Get refresh(which runs another POST REQ) duplicate bugs
    else:  # CAUSES THE BROWSER TO SEND GET REQ^
        u_form = UserUpdateForm(instance=request.user)#populate it with current info of loggedin user
        p_form = ProfileUpdateForm(instance=request.user.profile) #just by passing the instance of the object that it aspects

    context = {
        'u_form': u_form,  #keys are going to the variables that we will access in templates
        'p_form': p_form
    }
    return render(request,'users/profile.html',context) 