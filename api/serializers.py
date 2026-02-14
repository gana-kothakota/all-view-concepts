from rest_framework import serializers
from student.models import students
from employee.models import emplyee

class studentserializer(serializers.ModelSerializer):
    class Meta:
        model = students     # ✅ REQUIRED
        fields = '__all__'

class employeeserializer(serializers.ModelSerializer):
    class Meta:
        model = emplyee     # ✅ REQUIRED
        fields = '__all__'