from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def order_home(request):
    return render(request, 'orders/orders.html')




from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from books.models import Book
from orders.models import Order

@login_required
def place_order(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        
        if not address or not phone:
            messages.error(request, 'Please provide delivery address and phone number')
            return redirect('place_order', book_id=book_id)
        
        # Create order with ALL required fields
        order = Order.objects.create(
            user=request.user,
            book=book,
            quantity=1,
            price=book.price,  # IMPORTANT: Add the price
            address=address,
            phone=phone,
            recipient_name=name if name else request.user.username,
            status='Pending'
        )
        
        # Store order info in session for payment
        request.session['current_order_id'] = order.id
        request.session['delivery_address'] = address
        request.session['delivery_phone'] = phone
        request.session['delivery_name'] = name if name else request.user.username
        
        messages.success(request, f'Order #{order.id} created successfully!')
        
        # Redirect to payment page
        return redirect('payment_page', book_id=book_id)
    
    return render(request, 'orders/place_order.html', {'book': book})
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, "orders/my_orders.html", {"orders": orders})

from django.shortcuts import get_object_or_404, redirect
from orders.models import Order

# def cancel_order(request, order_id):
#     order = get_object_or_404(Order)

#     order.delete()

#     return redirect('my_orders')
from django.shortcuts import render, get_object_or_404
from .models import Book, Order

def payment_page(request, book_id):
    """Payment page view"""
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'orders/payment.html', {'book': book})

def order_success(request, book_id):
    """Order success page after COD"""
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'orders/order_success.html', {'book': book})

def payment_success(request, book_id):
    """Payment success page after online payment"""
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'books/payment_success.html', {'book': book})

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import Order, Book
import json


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from orders.models import Order
from books.models import Book
import json

@csrf_exempt
@login_required
def save_order(request):
    """Save order after successful payment"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            book_id = data.get('book_id')
            payment_id = data.get('payment_id')
            order_id = data.get('order_id')
            address = data.get('address')
            phone = data.get('phone')
            recipient_name = data.get('recipient_name', '')
            amount = data.get('amount')
            
            book = Book.objects.get(id=book_id)
            
            # Check if order already exists
            existing_order = Order.objects.filter(razorpay_order_id=order_id).first()
            
            if existing_order:
                # Update existing order with payment info
                existing_order.payment_id = payment_id
                existing_order.status = 'Processing'
                existing_order.save()
                order = existing_order
            else:
                # Create new order with all required fields
                order = Order.objects.create(
                    user=request.user,
                    book=book,
                    quantity=1,
                    price=amount if amount else book.price,  # IMPORTANT: Add price
                    address=address or request.session.get('delivery_address', ''),
                    phone=phone or request.session.get('delivery_phone', ''),
                    recipient_name=recipient_name or request.session.get('delivery_name', ''),
                    payment_id=payment_id,
                    razorpay_order_id=order_id,
                    status='Processing'
                )
            
            return JsonResponse({'success': True, 'order_id': order.id})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request'})