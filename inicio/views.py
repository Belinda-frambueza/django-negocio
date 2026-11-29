from django.shortcuts import render, redirect
from .models import Producto
from .forms import ProductoForm


def index(request):
    productos = Producto.objects.all().order_by('-id')

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('/admin/login/?next=/')
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = ProductoForm()

    return render(request, 'index.html', {'form': form, 'productos': productos})


def nosotros(request):
    return render(request, 'nosotros.html')