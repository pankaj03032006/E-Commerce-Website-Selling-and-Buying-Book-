from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/<int:id>/', views.book_detail, name='book_detail'),
    path('add-book/', views.add_book, name='add_book'),
    # path('login/', views.login_view, name='login'),
   
    path('order-success/', views.order_success, name='order_success'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('order-success/<int:order_id>/', views.order_success, name='order_success'),
    path('order/<int:book_id>/', views.place_order, name='place_order'),
    path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel_order'),
    path('pay/<int:book_id>/', views.payment_page, name='payment'),
    path('payment-success/<int:book_id>/', views.payment_success, name='payment_success'),
    # path('seller-dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('update-order/<int:order_id>/', views.update_order_status, name='update_order_status'),
  
    # CART SYSTEM URL
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('increase/<int:id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:id>/', views.decrease_quantity, name='decrease_quantity'),
    path('remove/<int:id>/', views.remove_from_cart, name='remove_from_cart'),
   
    # AUTH URLs
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    
    # SELLER URLs
    # path('seller-signup/', views.seller_signup, name='seller_signup'),
    path('sell-book/', views.sell_book, name='sell_book'),
    path('delete-book/<int:id>/', views.delete_book, name='delete_book'),
    path('edit-book/<int:id>/', views.edit_book, name='edit_book'),
    
    # ADDRESS MANAGEMENT URLs (using saved_addresses - with 'es')
    path('saved-addresses/', views.saved_addresses, name='saved_addresses'),
    path('add-address/', views.add_address, name='add_address'),
    path('edit-address/<int:address_id>/', views.edit_address, name='edit_address'),
    path('delete-address/<int:address_id>/', views.delete_address, name='delete_address'),
    path('set-default-address/<int:address_id>/', views.set_default_address, name='set_default_address'),
    path('get-addresses/', views.get_addresses, name='get_addresses'),
    
    # UTILITY URLs
    path('search-suggestions/', views.search_suggestions, name='search_suggestions'),
    path('check-auth/', views.check_auth, name='check_auth'),
]