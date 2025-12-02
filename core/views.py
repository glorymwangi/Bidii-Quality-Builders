# core/views.py
from django.views import generic
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.http import HttpResponse
from io import BytesIO
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
# --- New Import ---
from django.contrib.auth.mixins import LoginRequiredMixin 
# ------------------
from .models import Customer, Estimate, Job, Invoice
# --- Updated Import for Forms ---
from .forms import CustomerForm, EstimateForm, JobForm, MaterialOrderForm, InvoiceForm
# --------------------------------
from django.db.models import Sum, Count
from datetime import date, timedelta
import json 

# --- New: Customer Create View ---
class CustomerCreateView(LoginRequiredMixin, generic.CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'core/customer_form.html'
    # After creation, redirect to the customer list
    success_url = reverse_lazy('core:customer_list') 

# --- New: Job Create View ---
class JobCreateView(LoginRequiredMixin, generic.CreateView):
    model = Job
    form_class = JobForm
    template_name = 'core/job_form.html'
    # After creation, redirect to the job list
    success_url = reverse_lazy('core:job_list') 

# --- Existing Views Below ---

class DashboardView(generic.TemplateView):
    template_name = 'core/dashboard.html'
    # ... (rest of the code for DashboardView remains the same)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['num_customers'] = Customer.objects.count()
        ctx['num_estimates'] = Estimate.objects.count()
        ctx['num_jobs'] = Job.objects.count()
        ctx['num_unpaid_invoices'] = Invoice.objects.filter(paid=False).count()

        # Jobs by status (for Chart.js)
        raw = Job.objects.values('status').annotate(count=Count('id'))
        # This line requires the 'json' module
        ctx['jobs_by_status_json'] = json.dumps(list(raw)) 

        return ctx

def jobs_status_chart(request):
    data = Job.objects.values('status').annotate(count=Count('id'))
    labels = [d['status'] for d in data]
    counts = [d['count'] for d in data]
    fig, ax = plt.subplots()
    if counts:
        ax.pie(counts, labels=labels, autopct='%1.1f%%')
    else:
        ax.text(0.5, 0.5, 'No jobs', ha='center', va='center')
    ax.set_title('Jobs by Status')
    buf = BytesIO()
    fig.savefig(buf, format='png')
    plt.close(fig)
    buf.seek(0)
    return HttpResponse(buf.getvalue(), content_type='image/png')

class CustomerListView(LoginRequiredMixin, generic.ListView):
    model = Customer
    template_name = 'core/customer_list.html'
    context_object_name = 'customers'

class CustomerDetailView(LoginRequiredMixin, generic.DetailView):
    model = Customer
    template_name = 'core/customer_detail.html'

class EstimateCreateView(LoginRequiredMixin, generic.CreateView): # Added LoginRequiredMixin for security
    model = Estimate
    form_class = EstimateForm
    template_name = 'core/estimate_form.html'
    success_url = reverse_lazy('core:dashboard')

class JobListView(LoginRequiredMixin, generic.ListView):
    model = Job
    template_name = 'core/job_list.html'
    context_object_name = 'jobs'

class InvoiceListView(LoginRequiredMixin, generic.ListView):
    model = Invoice
    template_name = 'core/invoice_list.html'
    context_object_name = 'invoices'

class InvoiceDetailView(LoginRequiredMixin, generic.DetailView):
    model = Invoice
    template_name = 'core/invoice_detail.html'