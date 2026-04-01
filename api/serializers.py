 
from rest_framework import serializers
from api.models import Lead, Deal, Tenant, TenantUser, AuditLog
 
 
class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = '__all__'


class DealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deal
        fields = '__all__'
        
        
class TenantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tenant
        fields = '__all__'
        
        
class TenantUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = TenantUser
        fields = '__all__'
        
class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = '__all__'