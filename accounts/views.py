from django.conf import settings
from django.contrib import messages
from django.contrib.auth import logout
from django.core.mail import send_mail
from django.shortcuts import render, redirect

# Create your views here.

from . models import UserProfile,LoginTable

def userRegistration(request):

    login_table = LoginTable()
    user_profile = UserProfile()

    if request.method == 'POST':
        user_profile.username = request.POST['username']
        user_profile.firstname = request.POST['firstname']
        user_profile.lastname = request.POST['lastname']
        user_profile.email = request.POST['email']
        user_profile.profile_pic=request.FILES['profile_pic']
        user_profile.contact_number = request.POST['contact_number']
        user_profile.password = request.POST['password']
        user_profile.password2 = request.POST['password2']

        login_table.username = request.POST['username']
        login_table.firstname = request.POST['firstname']
        login_table.lastname = request.POST['lastname']
        login_table.email = request.POST['email']
        login_table.profile_pic = request.FILES['profile_pic']
        login_table.contact_number = request.POST['contact_number']
        login_table.password = request.POST['password']
        login_table.password2 = request.POST['password2']
        login_table.type = 'user'

        if request.POST['password'] == request.POST['password2']:
            user_profile.save()
            login_table.save()

            messages.info(request,'Registration success')
            return redirect('login')

        else:
            messages.info(request,'Password not matching')
            return redirect('register')
    return render(request,'accounts/register.html')

def loginPage(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user_details = LoginTable.objects.get(username=username, password=password)

            # check user type
            if user_details.type == 'user':
                request.session['username'] = username
                return redirect('user_profile')

            elif user_details.type == 'admin':
                request.session['username'] = username
                return redirect('admin_view')

        except LoginTable.DoesNotExist:
            messages.error(request, 'Invalid username or password')
            return redirect('login')

    return render(request,'accounts/login.html')

def admin_view(request):
    user_name = request.session['username']
    return render(request,'admin_templates/admin_dashboard.html',{'user_name':user_name})


def logout_view(request):

    logout(request)
    return redirect('login')


def forgot_password(request):
    if request.method == "POST":
        username = request.POST["username"]

        # Check if user exists
        if LoginTable.objects.filter(username=username).exists():
            return redirect('reset_password', username=username)
        else:
            messages.error(request, "Username not found!")

    return render(request, 'accounts/forgot_password.html')

def reset_password(request, username):
    user = LoginTable.objects.get(username=username)

    if request.method == "POST":
        password = request.POST["password"]
        password2 = request.POST["password2"]

        if password != password2:
            messages.error(request, "Passwords do not match!")
        else:
            user.password = password
            user.password2 = password2
            user.save()
            messages.success(request, "Password updated successfully! Login now.")
            return redirect('login')

    return render(request, 'accounts/reset_password.html', {'username': username})