from django.urls import path
from api.views import *

urlpatterns = [

    # AUTH
    path('auth/register/', register),
    path('auth/login/', login),

    # TENANT
    path('tenant/me/', tenant_me),
    path('tenant/users/add/', tenant_add_user),

    # LEADS
    path('leads/', lead_list),
    path('leads/create/', lead_create),

    # DEALS
    path('deals/', deal_list),
    path('deals/create/', deal_create),

    # AUDIT
    path('audit/', audit_logs),
]