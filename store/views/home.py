from django.shortcuts import render , redirect , HttpResponseRedirect
from store.models.product import Products
from store.models.category import Category
from django.views import View

# Create your views here.
class Index(View):
    def post(self , request):
        product = request.POST.get('product')
        remove = request.POST.get('remove')
        cart = request.session.get('cart')
        if cart:
            quantity = cart.get(product)
            if quantity:
                if remove:
                    if quantity<=1:
                        cart.pop(product)
                    else:
                        cart[product]  = quantity-1
                else:
                    cart[product]  = quantity+1
            else:
                cart[product] = 1
        else:
            cart = {}
            cart[product] = 1

        request.session['cart'] = cart
        return redirect('homepage')

    def get(self , request):
        return HttpResponseRedirect(f'/store{request.get_full_path()[1:]}')

# UPDATED STORE FUNCTION WITH SEARCH LOGIC
def store(request):
    cart = request.session.get('cart')
    if not cart:
        request.session['cart'] = {}
    
    products = None
    categories = Category.get_all_categories()
    
    # Get parameters from the URL
    categoryID = request.GET.get('category')
    search_query = request.GET.get('search') 

    if categoryID:
        # Filter by category if one is selected
        products = Products.get_all_products_by_categoryid(categoryID)
    elif search_query:
        # Filter by product name (Case-insensitive search)
        products = Products.objects.filter(name__icontains=search_query)
    else:
        # Show all products by default
        products = Products.get_all_products()

    data = {}
    data['products'] = products
    data['categories'] = categories

    return render(request, 'index.html', data)