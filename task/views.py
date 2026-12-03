from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import OrderForm
from .models import Order, Product


def home(request):
    return render(request, "home.html", {"products": Product.objects.all()})


def buy(request, id):
    product = get_object_or_404(Product, id=id)
    form = OrderForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        order = form.save(commit=False)
        order.product = product
        order.total = product.price * order.quantity
        order.save()
        return redirect("success", id=order.id)

    return render(
        request,
        "buy.html",
        {
            "product": product,
            "form": form,
            "date": timezone.localdate(),
        },
    )


def success(request, id):
    order = get_object_or_404(Order, id=id)
    return render(request, "success.html", {"order": order})
