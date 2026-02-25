from django.shortcuts import render,redirect
from learnapp.forms import UserForm,UserProfileForm,UserUpdateForm,UserProfileUpdateForm
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from foods.models import FoodItems

# Create your views here.

def registration(request):
    registered = False
    if request.method == 'POST':
        form1 = UserForm(request.POST)
        form2 = UserProfileForm(request.POST,request.FILES) 
        if form1.is_valid() and form2.is_valid():
            user = form1.save()
            user.set_password(user.password)
            user.save()

            profile = form2.save(commit=False)
            profile.user = user #connecting two models to save the final data
            profile.save()
            registered = True
    else:
        form1 = UserForm() 
        form2 = UserProfileForm()
        
    context = {
        'form1':form1,
        'form2':form2,
        'registered':registered
    }
    return render(request,"registration.html",context)

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
  
        user = authenticate(username=username,password=password)

        if user:
            if user.is_active:
                login(request, user)
                return redirect('home')
            else:
                return HttpResponse("user is not active")
        else:
            return HttpResponse("pls check your cred...!!")

    return render(request,'login.html',{})

@login_required(login_url="login")  
def home(request):
    top_foods = FoodItems.objects.all()
    return render(request, 'home.html', {'top_foods': top_foods})


@login_required(login_url="login")
def user_logout(request):
    logout(request)
    return redirect("login")

@login_required(login_url="login") 
def userprofile(request):
    # user = request.user
    # try:
    #     profile = user.userdetails  
    #     context = {'user': user, 'profile': profile}
    # except UserDetails.DoesNotExist:
    #     context = {'user': user, 'profile': None}
    return render(request, 'profile.html')

@login_required(login_url="login") 
def userupdate(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST,instance=request.user)
        form1 = UserProfileUpdateForm(request.POST,request.FILES,instance=request.user.userdetails)
        if form.is_valid() and form1.is_valid():
            user = form.save()
            user.save()

            profile = form1.save(commit=False)
            profile.user = user
            profile.save()
            return redirect("profile")
    else:
        form = UserUpdateForm(instance=request.user)
        form1 = UserProfileUpdateForm(instance=request.user.userdetails)
    context = {
        'form':form,
        'form1':form1
    }
    return render(request,'update.html',context)


