from django.urls import path

from measurement.views import CreateGetSensorView, SensorView, UpdateMeasurement

urlpatterns = [
path('sensors/', CreateGetSensorView.as_view()),
path('sensors/<pk>/', SensorView.as_view()),
path('measurements/', UpdateMeasurement.as_view())
]
