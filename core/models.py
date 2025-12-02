from django.db import models
from django.utils import timezone
import uuid
from datetime import date, timedelta # <-- Added import for date/timedelta

# --- Helper Functions (Must be defined outside a class for serialization) ---

def generate_invoice_number():
    """Generates a short, unique string for the invoice number."""
    return str(uuid.uuid4())[:8]

def get_default_due_date():
    """Returns a default due date 30 days from the current date."""
    # Using timezone.now().date() if you use timezone.now elsewhere, 
    # but date.today() is simpler for a DateField default.
    return date.today() + timedelta(days=30) 

# --------------------------------------------------------------------------

class Customer(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Estimate(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='estimates')
    summary = models.CharField(max_length=255)
    details = models.TextField(blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    estimated_date = models.DateField(blank=True, null=True)
    sent = models.BooleanField(default=False)

    def __str__(self):
        return f"Estimate #{self.id} for {self.customer.name}"

class Job(models.Model):
    estimate = models.OneToOneField(Estimate, on_delete=models.CASCADE, related_name='job')
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    STATUS_PENDING = 'Pending'
    STATUS_ONGOING = 'Ongoing'
    STATUS_COMPLETED = 'Completed'
    STATUS_CANCELLED = 'Cancelled'
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_ONGOING, 'Ongoing'),
        (STATUS_COMPLETED, 'Completed'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    materials_ordered = models.BooleanField(default=False)

    def __str__(self):
        return f"Job #{self.id} ({self.estimate.customer.name})"

class MaterialOrder(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='material_orders')
    material_name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    ordered_at = models.DateTimeField(auto_now_add=True)

    @property
    def total(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.material_name} x{self.quantity} for Job #{self.job.id}"

class Invoice(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='invoices')
    # FIX 1: Replaced lambda with serializable named function
    invoice_number = models.CharField(
        max_length=50, 
        unique=True, 
        default=generate_invoice_number # <-- Now using named function
    )
    issued_at = models.DateTimeField(auto_now_add=True)
    # FIX 2: Added a default function for the required due_date field
    due_date = models.DateField(
        default=get_default_due_date, # <-- Using named function
    )
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Invoice {self.invoice_number} (Job #{self.job.id})"