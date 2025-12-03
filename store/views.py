from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse
from .models import CellPhone, Accessory, Case
from .forms import CellPhoneForm, AccessoryForm, CaseForm


def index(request):
    cellphones = CellPhone.objects.order_by("-updated_at")
    accessories = Accessory.objects.order_by("-updated_at")
    cases = Case.objects.order_by("-updated_at")
    return render(request, "index.html", {
        "cellphones": cellphones,
        "accessories": accessories,
        "cases": cases,
    })


class StoreLoginView(LoginView):
    template_name = "login.html"


class StoreLogoutView(LogoutView):
    next_page = "/"


@login_required
def dashboard(request):
    context = {
        "cellphones": CellPhone.objects.order_by("-updated_at"),
        "accessories": Accessory.objects.order_by("-updated_at"),
        "cases": Case.objects.order_by("-updated_at"),
    }
    return render(request, "dashboard.html", context)


@login_required
def create_cellphone(request):
    if request.method == "POST":
        form = CellPhoneForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = CellPhoneForm()
    return render(request, "store/form_cellphone.html", {"form": form, "title": "Agregar Celular"})


@login_required
def edit_cellphone(request, pk):
    obj = get_object_or_404(CellPhone, pk=pk)
    if request.method == "POST":
        form = CellPhoneForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = CellPhoneForm(instance=obj)
    return render(request, "store/form_cellphone.html", {"form": form, "title": "Editar Celular"})


@login_required
def delete_cellphone(request, pk):
    if request.method == "POST":
        obj = get_object_or_404(CellPhone, pk=pk)
        obj.delete()
        return redirect("dashboard")
    return redirect("dashboard")


@login_required
def create_accessory(request):
    if request.method == "POST":
        form = AccessoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = AccessoryForm()
    return render(request, "store/form_accessory.html", {"form": form, "title": "Agregar Accesorio"})


@login_required
def edit_accessory(request, pk):
    obj = get_object_or_404(Accessory, pk=pk)
    if request.method == "POST":
        form = AccessoryForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = AccessoryForm(instance=obj)
    return render(request, "store/form_accessory.html", {"form": form, "title": "Editar Accesorio"})


@login_required
def delete_accessory(request, pk):
    if request.method == "POST":
        obj = get_object_or_404(Accessory, pk=pk)
        obj.delete()
        return redirect("dashboard")
    return redirect("dashboard")


@login_required
def create_case(request):
    if request.method == "POST":
        form = CaseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = CaseForm()
    return render(request, "store/form_case.html", {"form": form, "title": "Agregar Funda"})


@login_required
def edit_case(request, pk):
    obj = get_object_or_404(Case, pk=pk)
    if request.method == "POST":
        form = CaseForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = CaseForm(instance=obj)
    return render(request, "store/form_case.html", {"form": form, "title": "Editar Funda"})


@login_required
def delete_case(request, pk):
    if request.method == "POST":
        obj = get_object_or_404(Case, pk=pk)
        obj.delete()
        return redirect("dashboard")
    return redirect("dashboard")
