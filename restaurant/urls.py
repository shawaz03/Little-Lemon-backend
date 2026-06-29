from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'bookings', views.BookingViewSet, basename='booking')

urlpatterns = [
    path('', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('book/', views.book, name="book"),
    path('reservations/', views.reservations, name="reservations"),
    path('menu/', views.menu, name="menu"),
    path('menu_item/<int:pk>/', views.display_menu_item, name="menu_item"),  
    path('bookings', views.bookings, name='bookings'), 
    
    # REST API routes
    path('api/menu/', views.MenuItemsView.as_view(), name='api-menu-list'),
    path('api/menu/<int:pk>', views.SingleMenuItemView.as_view(), name='api-menu-detail'),
    path('api/', include(router.urls)),
]