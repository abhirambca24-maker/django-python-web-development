from itertools import product

from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login

from Myapp.models import *
# Create your views here.


def login_get(request):
    return render(request, "login.html")
def login_post(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(request,username=username,password=password)
        if user is not None:
            if user.group.filter(name="admin").exists():
                login(request,user)
                return redirect('/Myapp/admin_home')
            elif user.groups.filter(name="user").exists():
                login(request,user)
                return redirect('/Myapp/user__home/')
            else:
                return redirect('/Myapp/login_get/')
        else:
            return redirect('/Myapp/login_get/')
    return render(request,'login.html')


                
                


def admin_category(request):
    return render(request,'admin/addcategory.html')

def admin_category_post(request):
    if request.method=="POST":
        category_name=request.POST["category_name"]
        ab= category_table() 
        ab.category=category_name
        ab.save()         
        return redirect('/Myapp/admin_category/')
    return render(request,'admin/addcategory.html')

def admin_product_post(request):
    if request.method=="POST":
        product_name=request.POST["product_name"]
        product_img=request.POST["product_img"]
        price=request.POST["price"]
        quantity=request.POST["quantity"]
        
        ab=product_table()
        ab.product_name=product_name
        ab.product_img=product_img
        ab.price=price
        ab.quantity=quantity
        
        ab.save()
    return render(request,'admin/addproduct.html')

def admin_category_view(request):
    abc=category_table.objects.all()
    return render(request,'admin/viewcategory.html',{" categories":abc})   
  

def admin_product(request):
    abc=category_table.objects.all()
    return render(request,'admin/addproduct.html',{"data":abc}) 

def admin_editcategory(request):
    return render(request,'admin/editcategory.html')

def admin_editproduct(request):
    return render(request,'admin/editproduct.html')

def admin_home(request):
    return render(request,'admin/home.html')

def admin_sendreplay(request):
    return render(request,'admin/sendreplay.html')

def admin_viewcategory(request):
    abc=category_table.objects.all()
    return render(request,'admin/viewcategory.html',{"data":abc})

def admin_viewcomplaint(request):
    abc=complaint_table.objects.all()
    return render(request,'admin/viewcomplaint.html',{"data":abc})

def admin_viewproduct(request):
    abc=product_table.objects.all()
    return render(request,'admin/viewproduct.html',{"data":abc})

def user_viewcomplaint(request):
    abc=complaint_table.objects.filter(user=request.user)
    return render(request,'user/viewcomplaint.html',{"data":abc})

def user_viewproduct(request):
    abc=product_table.objects.all()
    return render(request,'user/viewproduct.html',{"data":abc})
 
def user_viewcategory(request):
    abc=category_table.objects.all()
    return render(request,'user/viewcategory.html',{"data":abc}) 

def user_register(request):
    return render(request,'register.html')

def user_login(request):
    return render(request,'login.html')

#############################user views##############################


def user_viewcomplaint(request):
    abc=complaint_table.objects.filter(user=request.user)
    return render(request,'user/viewcomplaint.html',{"data":abc})

def user_viewproduct(request):
    abc=product_table.objects.all()
    return render(request,'user/viewproduct.html',{"data":abc})

def register(request):
    return render(request,'register.html')

