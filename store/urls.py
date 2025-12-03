from django.urls import path
from .views import (
    index,
    StoreLoginView,
    StoreLogoutView,
    dashboard,
    create_cellphone,
    edit_cellphone,
    delete_cellphone,
    create_accessory,
    edit_accessory,
    delete_accessory,
    create_case,
    edit_case,
    delete_case,
)


urlpatterns = [
    path('', index, name='index'),
    path('login/', StoreLoginView.as_view(), name='login'),
    path('logout/', StoreLogoutView.as_view(), name='logout'),
    path('dashboard/', dashboard, name='dashboard'),

    path('cellphones/new/', create_cellphone, name='create_cellphone'),
    path('cellphones/<int:pk>/edit/', edit_cellphone, name='edit_cellphone'),
    path('cellphones/<int:pk>/delete/', delete_cellphone, name='delete_cellphone'),

    path('accessories/new/', create_accessory, name='create_accessory'),
    path('accessories/<int:pk>/edit/', edit_accessory, name='edit_accessory'),
    path('accessories/<int:pk>/delete/', delete_accessory, name='delete_accessory'),

    path('cases/new/', create_case, name='create_case'),
    path('cases/<int:pk>/edit/', edit_case, name='edit_case'),
    path('cases/<int:pk>/delete/', delete_case, name='delete_case'),
]
