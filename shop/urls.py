from django.urls import path



from .views import (
    AvtosalonListAPIView, AvtosalonCreateAPIView,
    AvtosalonEditAPIView, AvtosalonDeleteAPIView,
    TransportListAPIView, TransportCreateAPIView,
    TransportEditAPIView, TransportDeleteAPIView,
)

urlpatterns = [
    # eski path'laringiz shu yerda qoladi

    path('avtosalons/', AvtosalonListAPIView.as_view()),
    path('avtosalons/create/', AvtosalonCreateAPIView.as_view()),
    path('avtosalons/<int:pk>/edit/', AvtosalonEditAPIView.as_view()),
    path('avtosalons/<int:pk>/delete/', AvtosalonDeleteAPIView.as_view()),

    path('transports/', TransportListAPIView.as_view()),
    path('transports/create/', TransportCreateAPIView.as_view()),
    path('transports/<int:pk>/edit/', TransportEditAPIView.as_view()),
    path('transports/<int:pk>/delete/', TransportDeleteAPIView.as_view()),
]