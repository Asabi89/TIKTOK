from django.contrib import admin
from .models import AccountRequest, PayPalRequest, PerfectMoneyRequest


@admin.register(AccountRequest)
class AccountRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'platform', 'experience', 'status', 'created_at')
    list_filter = ('platform', 'status', 'experience', 'created_at')
    search_fields = ('full_name', 'email', 'preferred_username', 'niche')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Account Details', {
            'fields': ('platform', 'preferred_username', 'niche', 'description', 'experience')
        }),
        ('Links', {
            'fields': ('website', 'instagram'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('status', 'created_at', 'updated_at'),
        }),
    )


@admin.register(PayPalRequest)
class PayPalRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'account_type', 'country', 'status', 'created_at')
    list_filter = ('account_type', 'status', 'country', 'created_at')
    search_fields = ('full_name', 'email', 'business_name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Account Details', {
            'fields': ('account_type', 'business_name', 'country', 'currency', 'description')
        }),
        ('Links', {
            'fields': ('website',),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('status', 'created_at', 'updated_at'),
        }),
    )


@admin.register(PerfectMoneyRequest)
class PerfectMoneyRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'service_type', 'amount', 'status', 'created_at')
    list_filter = ('service_type', 'status', 'crypto_type', 'preferred_payment', 'created_at')
    search_fields = ('full_name', 'email', 'wallet_address')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Service Details', {
            'fields': ('service_type', 'amount', 'crypto_type', 'wallet_address', 'preferred_payment', 'description')
        }),
        ('Status', {
            'fields': ('status', 'created_at', 'updated_at'),
        }),
    )
