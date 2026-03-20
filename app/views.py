from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Bank,Transcation
from datetime import timedelta
from django.utils import timezone
# Create your views here.

def home_views(request):
  if not request.user.is_authenticated:
    return render(request,"home.html")
  
  bank,created=Bank.objects.get_or_create(user=request.user)
  
  return render(request,'home.html',{'account_nbr':bank.account_nbr,
                                     'balance':bank.balance})

def login_views(request):
  if request.method=='POST':
    username=request.POST.get('username')
    password=request.POST.get('password')
    
    user=authenticate(request,username=username,password=password)
    
    if user is not None:
      auth_login(request,user)
      return redirect('home')
    else:
      return render(request,'login.html',{'error':"Invalid Username or Password"})     
    
  return render(request,'login.html')


def register_views(request):
  if request.method=='POST':
    username=request.POST.get('username')
    email=request.POST.get('email')
    password=request.POST.get('password')
    password2=request.POST.get('password2')
    
    if (password!=password2):
      return render(request,'register.html',{'error':'Incorrect Password'})
    
    if User.objects.filter(username=username).first():
     return render(request,'register.html',{'error':'username is already exists'})
   
    if User.objects.filter(email=email).first():
     return render(request,'register.html',{'error':'email is already exists'})
   
    
    user=User.objects.create_user(username=username,email=email,password=password)
    
    Bank.objects.create(user=user)
    
    return redirect('home')
     
    
  return render(request,'register.html')

def logout_views(request):
  auth_logout(request)
  return redirect ('home')
 
 
 
@login_required(login_url='login')  
def deposit_views(request):
   if request.method=='POST':
   
    account_nbr=request.POST.get('account_nbr','').strip()
    amount=request.POST.get('amount')
    
    
    
    if not amount:
     return render(request,'deposit.html',{'error':'Amount is required'})
    
    amount=float(amount)  
    if amount<=0:
        return render(request,'deposit.html',{'error':'Please Enter Valid Aount '})
      
    
   
    account=Bank.objects.filter(account_nbr=account_nbr,user=request.user).first()
    
    if account is  None:
       return render(request,'deposit.html',{'error':'Please enter correct account Number'})
     
     
    account.balance+=amount
    account.save()
    
    Transcation.objects.create(user=request.user
                               ,amount=amount,
                               type="deposit")
    return redirect("home") 
   return render(request,'deposit.html')


@login_required(login_url='login')
def transcation(request):
  clear_history(request)
  slips=Transcation.objects.filter(user=request.user).order_by('-created_at')
  return render(request,'transcation.html',{'slips':slips})




@login_required(login_url='login')
def withdraw_viwes(request):
  if request.method=='POST':
    account_nbr=request.POST.get('account_nbr')
    amount=request.POST.get('amount')
    
    bank=Bank.objects.filter(account_nbr=account_nbr).first()
    
    if bank is None:
      return render(request,'withdraw.html',{'error':"Invalid Account Number"})
    
    amount=float(amount)
    if amount<=0:
        return render(request,'withdraw.html',{'error':"Please enter valid  amount"})
    if amount>bank.balance:
          return render(request,'withdraw.html',{'error':"Insufficient Amount"})
    bank.balance-=amount
    bank.save()
    
    
    Transcation.objects.create(user=request.user,amount=amount,type="Withdraw")
    return redirect('home')
  
  return render(request,'withdraw.html')  
    
def clear_history(request):
  one_week_ago=timezone.now()-timedelta(days=7)    
  Transcation.objects.filter(user=request.user,created_at__lt=one_week_ago).delete()
 