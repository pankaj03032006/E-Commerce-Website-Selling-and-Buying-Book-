from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.db import IntegrityError
# from .models import Seller  # Commented out - Seller model moved to accounts app
from accounts.models import Seller  # Import from accounts instead
import re

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            User.objects.create_user(username=username, password=password)
            return redirect('login')

    return render(request, 'accounts/signup.html')


def customer_login(request):
    """Regular customer login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'accounts/customer_login.html')


def seller_login(request):
    """Seller login - only for users with seller profile"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Check if user has a seller profile
            try:
                seller = Seller.objects.get(user=user)
                login(request, user)
                messages.success(request, f'Welcome back {user.username}!')
                return redirect('seller_dashboard')
            except Seller.DoesNotExist:
                messages.error(request, 'You are not registered as a seller. Please sign up as a seller first.')
                return redirect('seller_signup')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'accounts/seller_login.html')

def seller_signup(request):
    if request.method == 'POST':
        # ... all your validation code ...
        
        # Create the user and seller profile
        try:
            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=fullname
            )
            
            # Create full address
            full_address = f"{address}"
            if city:
                full_address += f", {city}"
            if state:
                full_address += f", {state}"
            if pincode:
                full_address += f" - {pincode}"
            
            # Create seller profile
            seller = Seller.objects.create(
                user=user,
                shop_name=shop_name if shop_name else f"{fullname}'s Book Store",
                phone=phone,
                address=full_address,
                gst_number=gst_number if gst_number else None,
                is_approved=True
            )
            
            print(f"Seller created with ID: {seller.id}")  # Debug print
            
            # Log the user in
            login(request, user)
            
            # Verify seller was created
            seller_check = Seller.objects.filter(user=user).first()
            if seller_check:
                print(f"Seller verification passed: {seller_check.id}")
                messages.success(request, f'Seller account created successfully! Welcome {fullname}.')
                return redirect('seller_dashboard')
            else:
                print("Seller verification FAILED!")
                messages.error(request, 'Error creating seller profile. Please try again.')
                return redirect('seller_signup')
            
        except Exception as e:
            print(f"Error: {str(e)}")
            messages.error(request, f'Error creating account: {str(e)}')
            return redirect('seller_signup')
    
    return render(request, 'accounts/seller_signup.html')
   


@login_required
def seller_dashboard(request):
    print(f"User: {request.user.username}")  # Debug print
    print(f"User ID: {request.user.id}")  # Debug print
    
    # Check if user has seller profile
    try:
        seller = Seller.objects.get(user=request.user)
        print(f"Seller found: {seller.id}")  # Debug print
        print(f"Is approved: {seller.is_approved}")  # Debug print
        
        if not seller.is_approved:
            messages.warning(request, 'Your seller account is pending approval.')
            return render(request, 'accounts/seller_pending.html')
        
        # Get seller's books
        books = Book.objects.filter(seller=request.user)
        total_books = books.count()
        
        context = {
            'books': books,
            'total_books': total_books,
            'seller': seller
        }
        return render(request, 'accounts/seller_dashboard.html', context)
        
    except Seller.DoesNotExist:
        print("No seller profile found!")  # Debug print
        messages.error(request, 'You are not registered as a seller. Please register as a seller first.')
        return redirect('seller_signup')
      
@login_required
def check_seller_status(request):
    """Debug view to check seller status"""
    try:
        seller = Seller.objects.get(user=request.user)
        return JsonResponse({
            'has_seller': True,
            'is_approved': seller.is_approved,
            'seller_id': seller.id,
            'shop_name': seller.shop_name
        })
    except Seller.DoesNotExist:
        return JsonResponse({
            'has_seller': False,
            'error': 'No seller profile found'
        })
    
from django.http import JsonResponse

@login_required
def check_seller_status(request):
    """Debug view to check if user has seller profile"""
    try:
        seller = Seller.objects.get(user=request.user)
        return JsonResponse({
            'has_seller': True,
            'seller_id': seller.id,
            'is_approved': seller.is_approved,
            'shop_name': seller.shop_name
        })
    except Seller.DoesNotExist:
        return JsonResponse({
            'has_seller': False,
            'error': 'No seller profile found'
        })