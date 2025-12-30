from django.db import models
from django.core.validators import URLValidator

STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('completed', 'Completed'),
]

EXPERIENCE_CHOICES = [
    ('beginner', 'Beginner'),
    ('intermediate', 'Intermediate'),
    ('advanced', 'Advanced'),
]


class BaseRequest(models.Model):
    """Base model for all service requests"""
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ['-created_at']


class AccountRequest(BaseRequest):
    """TikTok/YouTube Account Creation"""
    PLATFORM_CHOICES = [
        ('tiktok', 'TikTok'),
        ('youtube', 'YouTube'),
        ('both', 'Both TikTok & YouTube'),
    ]

    platform = models.CharField(max_length=10, choices=PLATFORM_CHOICES)
    preferred_username = models.CharField(max_length=100)
    niche = models.CharField(max_length=100, help_text="Content niche (e.g., Gaming, Beauty, Education)")
    description = models.TextField(help_text="Brief description of your content")
    website = models.URLField(blank=True, null=True)
    instagram = models.CharField(max_length=100, blank=True)
    experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='beginner')

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Account Requests"

    def __str__(self):
        return f"{self.full_name} - {self.platform}"


class PayPalRequest(BaseRequest):
    """PayPal Account Creation"""
    account_type = models.CharField(
        max_length=20,
        choices=[
            ('personal', 'Personal'),
            ('business', 'Business'),
        ],
        default='personal'
    )
    business_name = models.CharField(max_length=200, blank=True, help_text="Business name if creating business account")
    country = models.CharField(max_length=100)
    currency = models.CharField(max_length=3, default='USD', help_text="Currency code (e.g., USD, EUR)")
    description = models.TextField(help_text="Purpose of the PayPal account")
    website = models.URLField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "PayPal Requests"

    def __str__(self):
        return f"{self.full_name} - PayPal ({self.account_type})"


class PerfectMoneyRequest(BaseRequest):
    """Perfect Money Crypto Account Creation & Trading"""
    SERVICE_TYPE_CHOICES = [
        ('create', 'Account Creation'),
        ('buy', 'Buy Crypto'),
        ('sell', 'Sell Crypto'),
        ('exchange', 'Exchange'),
    ]

    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2, help_text="Amount in USD")
    crypto_type = models.CharField(
        max_length=20,
        choices=[
            ('bitcoin', 'Bitcoin'),
            ('ethereum', 'Ethereum'),
            ('usdt', 'USDT'),
            ('other', 'Other'),
        ],
        blank=True
    )
    wallet_address = models.CharField(max_length=255, blank=True, help_text="Your wallet address for transfers")
    description = models.TextField(help_text="Details about your request")
    preferred_payment = models.CharField(
        max_length=50,
        choices=[
            ('bank_transfer', 'Bank Transfer'),
            ('card', 'Credit/Debit Card'),
            ('crypto', 'Crypto'),
            ('other', 'Other'),
        ],
        default='bank_transfer'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Perfect Money Requests"

    def __str__(self):
        return f"{self.full_name} - Perfect Money ({self.service_type})"
