from django.shortcuts import render,redirect,get_object_or_404
from myproject.views import*
from myApp.models import*
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from myApp.forms import*

def signin_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_Password')
        user_type = request.POST.get('user_type')

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('signin_page')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('signin_page')

        # Create user
        CustomUser.objects.create_user(
            username=username,
            password=password,
            user_type=user_type,
        )
        messages.success(request, "Account created successfully. Please log in.")
        return redirect('login_page')

    return render(request, 'signin.html')

# login

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('home_page')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login_page')

    return render(request, 'login.html')


# log out
def log_out(request):
    logout(request)
    return redirect("login_page")


# change pasword
def change_pass(request):
    current_user=request.user
    if request.method == 'POST':
        current_password = request.POST.get("current_password")
        confirm_password = request.POST.get("confirm_password")
        new_password = request.POST.get("new_password")
        
        if check_password(current_password, request.user.password):

           
            if new_password == confirm_password:
                current_user.set_password(new_password)  
                current_user.save()
                update_session_auth_hash(request, current_user)
                return redirect("login_page")

    return render(request, "change_pass.html")


# home_page
def home_page(request):

    return render(request,"home.html")




# coppany_list
def company_list(request):
    
    companies = CompanyModel.objects.all()
    
    return render(request, "company_list.html", {"companies": companies})



# addcompany
def add_company(request):
    if request.method == 'POST':
        company_info = CompanyForm(request.POST)
        if company_info.is_valid():
            company_info.save()
            return redirect('company_list')
    else:
        company_info = CompanyForm() 

    return render(request, "addCompany.html", {'company_info': company_info})

# get_object_or_404 use na kore 

def edit_company(request, company_id):
    
    company = CompanyModel.objects.get(id=company_id)  


    if request.method == 'POST':
        form = CompanyForm(request.POST, instance=company)
        if form.is_valid():
            form.save()
            return redirect('company_list')
    else:
        form = CompanyForm(instance=company)

    return render(request, 'editCompany.html', {'form': form})


# delate company 

def delete_company(request, company_id):
   
    company = CompanyModel.objects.get(id=company_id)
    company.delete()
   
    return redirect('company_list')




