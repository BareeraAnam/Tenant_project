
from rest_framework.decorators import api_view
from rest_framework.response import Response

from api.models import Tenant, TenantUser, Lead, Deal, AuditLog


# auth
@api_view(['POST'])
def register(request):
    tenant = Tenant.objects.create(
        name=request.data["company_name"],
        slug=request.data["slug"]
    )

    TenantUser.objects.create_user(
        username=request.data["username"],
        password=request.data["password"],
        tenant=tenant,
        role="owner"
    )

    return Response({"message": "registered"})


@api_view(['POST'])
def login(request):
    return Response({"message": "login success"})


# tenant
@api_view(['GET'])
def tenant_me(request):
    return Response({"message": "tenant info"})


@api_view(['POST'])
def tenant_add_user(request):
    TenantUser.objects.create_user(
        username=request.data["username"],
        password=request.data["password"],
        tenant=request.user.tenant,
        role="sales_rep"
    )
    return Response({"message": "user added"})

# leads
@api_view(['GET'])
def lead_list(request):
    leads = Lead.objects.all()
    return Response([{"name": l.name} for l in leads])


@api_view(['POST'])
def lead_create(request):
    Lead.objects.create(
        tenant=request.user.tenant,
        name=request.data["name"],
        email=request.data["email"]
    )
    return Response({"message": "lead created"})

# deals
@api_view(['GET'])
def deal_list(request):
    deals = Deal.objects.all()
    return Response([{"title": d.title} for d in deals])


@api_view(['POST'])
def deal_create(request):
    Deal.objects.create(
        tenant=request.user.tenant,
        lead_id=request.data["lead_id"],
        title=request.data["title"],
        value=request.data["value"]
    )
    return Response({"message": "deal created"})

# audit
@api_view(['GET'])
def audit_logs(request):
    logs = AuditLog.objects.all()
    return Response([{"action": l.action} for l in logs])