from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from foods.forms import AddFoodForm,userForm
from foods.models import FoodItems, SizeChart, Basetype, Toppings, Sauces, cart, Order_details
from foods.utils import send_mail_view


# Create your views here.

@login_required(login_url='login')
def home(request):
    count = get_cart_count(request)
    return render(request,'foods/home.html',{'cart_count':count})

@login_required(login_url='login')
def profile(request):
    count = get_cart_count(request)
    return render(request,'foods/profile.html',{'user': request.user,
        'cart_count': count})

@login_required(login_url="login")
def Food_details(request,id=0):
    # take the single food item details based on the id
    fooditem = FoodItems.objects.get(id=id)
    count = get_cart_count(request)
    return render(request,'foods/foodDetails.html',{'fooditem':fooditem,'cart_count':count})

@login_required(login_url='login')
def get_cart_count(request):
    if request.user.is_authenticated:
        # .count() simply counts how many different items are in the cart
        return cart.objects.count()
    return 0


@login_required(login_url="login")
def allfoods(request):
    allfood = FoodItems.objects.all()

    category = request.GET.get('category')

    if category:
        allfood = FoodItems.objects.filter(Category=category)
    else:
        allfood = FoodItems.objects.all()

    count = get_cart_count(request)
    return render(request,"foods/allfoods.html",{'allfood':allfood,'category':category,'cart_count': count})


@login_required(login_url="login")
def add_to_cart(request, id=0):
    if int(id) > 0:
        fooditem = FoodItems.objects.get(id=id)

        # It will check if item is already in cart
        existing_item = cart.objects.filter(name=fooditem.name).first()
        if existing_item:
            # If exists, just increase quantity
            existing_item.quantity += 1
            existing_item.save()
        else:
            # If new, create it with quantity=1
            new_item = cart(
                name=fooditem.name,
                price=fooditem.price,
                rating=fooditem.rating,
                food_img=fooditem.food_img,
                quantity=1
            )
            new_item.save()
        return redirect('add_to_cart')

    cart_items = cart.objects.all()

    total_price = 0
    for item in cart_items:
        total_price += item.price * item.quantity
    
    count = get_cart_count(request)

    return render(request, "foods/add_to_cart.html", {'cart_items': cart_items,'total_price': total_price,'cart_count': count})

@login_required(login_url="login")
def customize_food(request, id):
    fooditem = FoodItems.objects.get(id=id)

    sizes = SizeChart.objects.all()
    bases = Basetype.objects.all()
    toppings = Toppings.objects.all()
    sauces = Sauces.objects.all()

    context = {
        'fooditem': fooditem,
        'sizes': sizes,
        'bases': bases,
        'toppings': toppings,
        'sauces': sauces,
    } 
    return render(request, "foods/customize.html", context)

@login_required(login_url="login")
def addfood(request):
    if request.method == 'POST':
        form = AddFoodForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("allfoods")
    else:
        form = AddFoodForm()  
    return render(request,'foods/addnewfood.html',{'form':form})

@login_required(login_url="login")
def delete_item(request,id):
    item = get_object_or_404(cart,id=id)
    item.delete()
    return redirect('add_to_cart')

@login_required(login_url="login")
def edit_item(request,id):
    item = get_object_or_404(cart,id=id)

    if request.method == 'POST':
        new_qty = request.POST.get('quantity')
        if new_qty and int(new_qty) > 0:
            item.quantity = int(new_qty)
            item.save()
        return redirect('add_to_cart')

    return render(request, "foods/edit.html",{'item':item}) 

@login_required(login_url='login')
def checkout(request):
    cart_items = cart.objects.all()
    if not cart_items:
        return redirect('allfoods')

    total_price = 0 
    total_qty = 0
    item_list = []

    # Calculate totals
    for item in cart_items:
        total_price += item.price * item.quantity
        total_qty += item.quantity
        item_list.append(f"{item.name} ({item.quantity} x {item.price})")

    food_deatils = ", ".join(item_list)

    # save order
    new_order = Order_details.objects.create(
        user = request.user,
        fooddetails=food_deatils,
        qty=total_qty,
        total_price=total_price
    )

    # clear cart
    cart.objects.all().delete()

    return redirect('order_details_view', id=new_order.id)


@login_required(login_url='login')
def order_details_view(request,id):
    order = get_object_or_404(Order_details, id=id)

    items_list = order.fooddetails.split(", ")

    return render(request,"foods/orderDetails.html",{'order':order,'items_list':items_list})

@login_required(login_url='login')
def payment_success(request):
    form = userForm()
    if request.method == 'POST':
        form = userForm(request.POST)
        if form.is_valid():
            print('success')
            email = form.cleaned_data['email']
            response = send_mail_view(email)
            print('Email sent')
            return response
    return render(request, "foods/success.html",{'form':form})



