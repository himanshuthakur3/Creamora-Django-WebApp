from django.shortcuts import render ,HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.shortcuts import redirect
from datetime import datetime
from home.models import Contact
from django.contrib import messages
from home.models import Order
from django.contrib.auth.decorators import login_required
from home.models import Cart

# Create your views here.

def index(request):
    # context set of variable
    context = {
        'variable1' :'himanshu',
        'variable2' :'rohit'
    }
    return render(request, 'index.html' , context)
    #return HttpResponse("hello world this is my first web site from django")  
    
@login_required       
def about(request):
    return render(request, 'about.html' )
    #return HttpResponse("about")
    
@login_required
def contact_us(request):
    if request.method == "POST":
        print("POST request received")
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')
        contact = Contact(name=name, email=email , phone=phone , desc=desc, date= datetime.today())
        contact.save()
        messages.success(request, "Profile details has been sent!")
        print("Data Saved")
    
    return render(request, 'contact.html'  )
    #return HttpResponse("contact me")


@login_required
def order(request):
    if request.method == "POST":
        print("POST request received")
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        flavor=request.POST.get('flavor')
        quantity=request.POST.get('quantity')
        order = Order(user=request.user,name= name, phone=phone , address = address , flavor= flavor, quantity= quantity)
        order.save()
        messages.success(request, "✅ Your Order Has Been Placed Successfully!")
        print("Data Saved")

    return render(request, 'order.html')

@login_required
def flavor(request):
    return render(request, 'flavor.html' )
    #return HttpResponse("about")
    
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('/register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully!")
        return redirect('/login')

    return render(request, 'register.html')    
    
def loginUser(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html') 

def logoutUser(request):
    logout(request)
    return redirect('/')



@login_required
def add_to_cart(request):

    if request.method == "POST":

        product_name = request.POST.get('product_name')
        price = request.POST.get('price')

        Cart.objects.create(
            user=request.user,
            product_name=product_name,
            price=price,
            quantity=1
        )

    return redirect('/cart')

@login_required
def cart(request):

    items = Cart.objects.filter(user=request.user)

    total = 0

    for item in items:
        total += item.price * item.quantity

    context = {
        'items': items,
        'total': total
    }

    return render(request, 'cart.html', context)

@login_required
def my_orders(request):

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'my_orders.html', {'orders': orders})

@login_required
def profile(request):
    return render(request, 'profile.html', {'user': request.user})