# core/urls.py
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    
    # --- New Paths for Creation ---
    path('customers/add/', views.CustomerCreateView.as_view(), name='customer_new'),
    path('jobs/schedule/', views.JobCreateView.as_view(), name='job_schedule'),
    # -----------------------------
    
    path('customers/', views.CustomerListView.as_view(), name='customer_list'),
    path('customers/<int:pk>/', views.CustomerDetailView.as_view(), name='customer_detail'),
    path('estimates/new/', views.EstimateCreateView.as_view(), name='estimate_new'),
    path('jobs/', views.JobListView.as_view(), name='job_list'),
    path('invoices/', views.InvoiceListView.as_view(), name='invoice_list'),
    path('invoices/<int:pk>/', views.InvoiceDetailView.as_view(), name='invoice_detail'),
    path('jobs_status_chart/', views.jobs_status_chart, name='jobs_status_chart'),
]