from django.shortcuts import render, redirect
from django.views import View
from store.models.customer import Customer
from store.models.product import Products
from store.models.orders import Order

class CheckOut(View):
    def post(self, request):
        # 1. Capture data from the POST request
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        payment_method = request.POST.get('payment_method') # Captured from your new modal field
        
        # 2. Get session data
        customer_id = request.session.get('customer')
        cart = request.session.get('cart')
        
        # 3. Validation: Ensure cart and customer exist
        if not customer_id:
            # If not logged in, redirect to login (adjust 'login' to your URL name)
            return redirect('login')
            
        if not cart:
            return redirect('cart')

        # 4. Fetch product objects based on IDs in the cart
        products = Products.get_products_by_id(list(cart.keys()))

        # 5. Create an individual Order record for each product in the cart
        for product in products:
            order = Order(
                customer=Customer(id=customer_id),
                product=product,
                price=product.price,
                address=address,
                phone=phone,
                quantity=cart.get(str(product.id)),
                payment_method=payment_method  # Passing the payment method to the model
            )
            order.save()
            
        # 6. Clear the cart session after successful order placement
        request.session['cart'] = {}

        # 7. Redirect back to cart or an orders page
        return redirect('cart')