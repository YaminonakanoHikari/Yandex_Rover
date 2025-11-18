from rest_framework import serializers
from .models import Rover

class RoverSerializer(serializers.ModelSerializer):
    # created_at будет read-only, клиент не сможет его изменять
    created_at = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Rover
        fields = ['id', 'name', 'model', 'created_at']

    # Проверка имени
    def validate_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Имя ровера не может быть пустым.")
        if 'bad' in value.lower():
            raise serializers.ValidationError("Имя ровера не должно содержать 'bad'.")
        return value

    # Общая валидация всех полей (по желанию)
    def validate(self, attrs):
        # Пример: если модель не указана, подставим дефолт
        if not attrs.get('model'):
            attrs['model'] = 'XR-Default'
        return attrs
