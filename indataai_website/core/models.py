from django.db import models

# Each class = one table in the database

class Service(models.Model):
    """Stores services like Web Dev, AI, Mobile Apps etc."""
    title = models.CharField(max_length=200)          # Short text
    description = models.TextField()                   # Long text
    icon_class = models.CharField(max_length=100, default='bi-gear-fill')  # Bootstrap icon
    order = models.IntegerField(default=0)             # Display order

    class Meta:
        ordering = ['order']  # Sort by order field

    def __str__(self):
        return self.title  # Shows title in admin panel


class Testimonial(models.Model):
    """Stores client reviews."""
    client_name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    feedback = models.TextField()
    rating = models.IntegerField(default=5)

    def __str__(self):
        return self.client_name


class Portfolio(models.Model):
    """Stores software products/projects."""
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField()
    tags = models.CharField(max_length=300)  # e.g. "Leads | Sales | Automation"

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Stores messages submitted via the contact form."""
    name = models.CharField(max_length=100)
    email = models.EmailField()                        # Validates email format
    phone = models.CharField(max_length=20, blank=True)  # Optional field
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # Auto-set on creation
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']  # Newest first

    def __str__(self):
        return f"{self.name} — {self.subject}"