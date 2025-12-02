from django.contrib import admin
from .models import Customer, Estimate, Job, MaterialOrder, Invoice

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')
    search_fields = ('name', 'email', 'phone')

@admin.register(Estimate)
class EstimateAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'summary', 'amount', 'created_at', 'sent')
    list_filter = ('sent',)
    raw_id_fields = ('customer',)

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('id', 'estimate', 'start_date', 'end_date', 'status', 'materials_ordered')
    list_filter = ('status',)

@admin.register(MaterialOrder)
class MaterialOrderAdmin(admin.ModelAdmin):
    list_display = ('material_name', 'job', 'quantity', 'unit_price', 'ordered_at')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'job', 'issued_at', 'due_date', 'total_amount', 'paid')
    list_filter = ('paid',)
