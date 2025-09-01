# TODO: опишите необходимые обработчики, рекомендуется использовать generics APIView классы:
# TODO: ListCreateAPIView, RetrieveUpdateAPIView, CreateAPIView
from rest_framework.generics import CreateAPIView, RetrieveUpdateAPIView, ListCreateAPIView

from measurement.serializers import SensorSerializer, MeasurementSerializer, SensorMeasurementSerializer

from measurement.models import Sensor, Measurement



class CreateGetSensorView(ListCreateAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

class SensorView(RetrieveUpdateAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorMeasurementSerializer

class UpdateMeasurement(CreateAPIView):
    queryset = Sensor.objects.all()
    serializer_class = MeasurementSerializer

