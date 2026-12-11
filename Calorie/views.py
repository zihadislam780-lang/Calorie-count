from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .forms import *
from datetime import date
# Create your views here.

def register(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request,'Password and confirm password does not match')
        elif User.objects.filter(username=username).exists():
            messages.error(request,'Username already exists')

        else:
            User.objects.create_user(username=username,email=email,password=password)
            messages.success(request,'Registraion successful. Please login')
            return redirect('login')

    return render(request,'register.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(email=username).exists():
            username = User.objects.get(email=username).username

        if User.objects.filter(username=username).exists():
            user = authenticate(username=username,password=password)

            if user is not None:
                login(request,user)
                return redirect('dashboard')
            else:
                messages.error(request,'Wrong password')

        else:
            messages.error(request,'Username or email does not exists')

    return render(request,'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def profile(request):
    profile_obj = Profile.objects.filter(user=request.user).first()

    if request.method == "POST":
        form = ProfileForm(request.POST,instance=profile_obj)
        if form.is_valid():
            p = form.save(commit=False)
            p.user = request.user
            p.save()
            messages.success(request,'Profile saved successfully')

    else:
        form = ProfileForm(instance=profile_obj)

    context = {'form':form}

    return render(request,'profile.html',context)


@login_required
def add_food(request):
    if request.method == "POST":
        form = FoodEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request,'Food item added successfully')
            form = FoodEntryForm()

    else:
        form = FoodEntryForm()

    context = {'form':form}

    return render(request,'add_food.html',context)


@login_required
def dashboard(request):
    profile_obj = Profile.objects.filter(user=request.user).first()

    if profile_obj is None:
        messages.error(request,'Please fill your profile first')
        return redirect('profile')

    if profile_obj.gender == "Male":
        bmr = 66.47 + (13.75 * profile_obj.weight) + (5.003 * profile_obj.height) - (6.755 * profile_obj.age)
    else:
        bmr = 655.1 + (9.563 * profile_obj.weight) + (1.850 * profile_obj.height) - (4.676 * profile_obj.age)

    today_foods = FoodEntry.objects.filter(user=request.user,date=date.today())
    total_consumed = 0
    for food in today_foods:
        total_consumed = total_consumed + food.calorie

    difference = bmr - total_consumed

    if difference > 0:
        guideline = 'You can still eat more calories today. To lose weight, keep your intake below the required calories; to gain weight, eat above it.'
    elif difference < 0:
        guideline = 'You have consumed more than required today. If you want to lose weight, try to reduce your calorie intake.'
    else:
        guideline = 'You have consumed exactly the required calories. Good for maintaining your weight.'

    context = {
        'profile': profile_obj,
        'bmr': round(bmr,2),
        'total_consumed': round(total_consumed,2),
        'difference': round(abs(difference),2),
        'is_over': difference<0,
        'guideline': guideline,
        'today_foods': today_foods
    }

    return render(request,'dashboard.html',context)

