from django.urls import path
from foods import views

urlpatterns = [
    path('allfoods/',views.allfoods,name='allfoods'),
    path('food/<int:id>',views.Food_details,name='food_details'),
    path('add_to_cart/', views.add_to_cart, name='add_to_cart'),
    path('add_to_cart/<int:id>', views.add_to_cart, name='add_to_cart'),
    path('customize/<int:id>/', views.customize_food, name='customize_food'),
    path('addnewfood', views.addfood, name='addnewfood'),
    path('delete_item/<int:id>/', views.delete_item, name='delete_item'),
    path('edit_item/<int:id>/', views.edit_item, name='edit_item'),
    path('checkout/', views.checkout, name='checkout'),
    path('order_details/<int:id>', views.order_details_view, name='order_details_view'),
    path('payment_success/',views.payment_success, name='payment_success'),
]
