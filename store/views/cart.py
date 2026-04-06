from django.shortcuts import render, redirect
from django.views import View
from store.models.product import Products

class Cart(View):
    def get(self, request):
        # 1. Get the cart dictionary from session (default to empty dict if None)
        cart = request.session.get('cart', {})
        
        # 2. Extract product IDs
        ids = list(cart.keys())
        
        # 3. Fetch products from database
        products = Products.get_products_by_id(ids)
        
        return render(request, 'cart.html', {'products': products})

    def post(self, request):
        product_id = request.POST.get('product')
        remove = request.POST.get('remove')         # Flag from '-' button
        delete_all = request.POST.get('delete_all') # Flag from red 'Remove' button
        cart = request.session.get('cart')

        if cart:
            quantity = cart.get(product_id)
            
            if quantity is not None:
                # OPTION 1: Red "Remove" button clicked (Delete entirely)
                if delete_all:
                    cart.pop(product_id)
                
                # OPTION 2: "-" button clicked (Subtract 1 or delete if it's the last one)
                elif remove:
                    if quantity <= 1:
                        cart.pop(product_id)
                    else:
                        cart[product_id] = quantity - 1
                
                # OPTION 3: "+" button clicked (Increase quantity)
                else:
                    cart[product_id] = quantity + 1
            
            # Save the updated cart dictionary back to the session
            request.session['cart'] = cart

        return redirect('cart')