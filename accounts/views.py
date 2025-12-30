from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from django.urls import reverse
from django.conf import settings
from urllib.parse import quote
import requests
from .models import AccountRequest, PayPalRequest, PerfectMoneyRequest
from .forms import AccountRequestForm, PayPalRequestForm, PerfectMoneyRequestForm

def home(request):
    """Home page with service overview"""
    return render(request, 'home.html')


# ============ TikTok/YouTube Account Creation ============

def create_account(request):
    """Handle account creation form"""
    if request.method == 'POST':
        form = AccountRequestForm(request.POST)
        if form.is_valid():
            account_request = form.save()
            messages.success(request, 'Votre demande a été sauvegardée et envoyée!')
            
            # Generate WhatsApp message
            whatsapp_message = generate_whatsapp_message(
                f"TikTok/YouTube Account Request",
                account_request
            )
            
            # Redirect to WhatsApp
            return redirect_to_whatsapp(whatsapp_message, account_request.pk)
    else:
        form = AccountRequestForm()
    
    return render(request, 'create_account.html', {'form': form})


def account_success(request, pk):
    """Success page showing confirmation"""
    account_request = get_object_or_404(AccountRequest, pk=pk)
    return render(request, 'success.html', {'account': account_request, 'service': 'TikTok/YouTube'})


# ============ PayPal Account Creation ============

def create_paypal(request):
    """Handle PayPal account creation"""
    if request.method == 'POST':
        form = PayPalRequestForm(request.POST)
        if form.is_valid():
            paypal_request = form.save()
            messages.success(request, 'Votre demande PayPal a été sauvegardée et envoyée!')
            
            # Generate WhatsApp message
            whatsapp_message = generate_paypal_message(paypal_request)
            
            # Redirect to WhatsApp
            return redirect_to_whatsapp(whatsapp_message, paypal_request.pk)
    else:
        form = PayPalRequestForm()
    
    return render(request, 'create_paypal.html', {'form': form})


def paypal_success(request, pk):
    """Success page for PayPal request"""
    paypal_request = get_object_or_404(PayPalRequest, pk=pk)
    return render(request, 'success.html', {'account': paypal_request, 'service': 'PayPal'})


def generate_paypal_message(paypal_request):
    """Generate WhatsApp message for PayPal request"""
    message = f"""
💳 *Nouvelle demande de création de compte PayPal*

👤 *Nom:* {paypal_request.full_name}
📧 *Email:* {paypal_request.email}
📱 *Téléphone:* {paypal_request.phone}
🏦 *Type de Compte:* {paypal_request.get_account_type_display()}
📍 *Pays:* {paypal_request.country}
💱 *Devise:* {paypal_request.currency}
🌐 *Site Web:* {paypal_request.website if paypal_request.website else 'N/A'}
📝 *Description:* {paypal_request.description}
🔗 *Numéro de référence:* #{paypal_request.pk}

Merci pour votre confiance! ✨
    """
    return message.strip()


# ============ Perfect Money Crypto ============

def create_perfectmoney(request):
    """Handle Perfect Money request"""
    if request.method == 'POST':
        form = PerfectMoneyRequestForm(request.POST)
        if form.is_valid():
            pm_request = form.save()
            messages.success(request, 'Votre demande Perfect Money a été sauvegardée et envoyée!')
            
            # Generate WhatsApp message
            whatsapp_message = generate_perfectmoney_message(pm_request)
            
            # Redirect to WhatsApp
            return redirect_to_whatsapp(whatsapp_message, pm_request.pk)
    else:
        form = PerfectMoneyRequestForm()
    
    return render(request, 'create_perfectmoney.html', {'form': form})


def perfectmoney_success(request, pk):
    """Success page for Perfect Money request"""
    pm_request = get_object_or_404(PerfectMoneyRequest, pk=pk)
    return render(request, 'success.html', {'account': pm_request, 'service': 'Perfect Money'})


def generate_perfectmoney_message(pm_request):
    """Generate WhatsApp message for Perfect Money request"""
    message = f"""
💰 *Nouvelle demande Perfect Money*

👤 *Nom:* {pm_request.full_name}
📧 *Email:* {pm_request.email}
📱 *Téléphone:* {pm_request.phone}
🔑 *Type de Service:* {pm_request.get_service_type_display()}
💵 *Montant:* ${pm_request.amount} USD
🪙 *Crypto:* {pm_request.get_crypto_type_display() if pm_request.crypto_type else 'N/A'}
🏦 *Mode de Paiement:* {pm_request.get_preferred_payment_display()}
👛 *Adresse Portefeuille:* {pm_request.wallet_address if pm_request.wallet_address else 'N/A'}
📝 *Description:* {pm_request.description}
🔗 *Numéro de référence:* #{pm_request.pk}

Merci pour votre confiance! ✨
    """
    return message.strip()


# ============ WhatsApp Integration ============

def generate_whatsapp_message(service_name, account_request):
    """Generate generic WhatsApp message"""
    if isinstance(account_request, AccountRequest):
        message = f"""
🎬 *Nouvelle demande de création de compte*

👤 *Nom:* {account_request.full_name}
📧 *Email:* {account_request.email}
📱 *Téléphone:* {account_request.phone}
🎯 *Plateforme:* {account_request.get_platform_display()}
👤 *Nom d'utilisateur:* @{account_request.preferred_username}
🎪 *Niche:* {account_request.niche}
📝 *Description:* {account_request.description}
💼 *Expérience:* {account_request.get_experience_display()}
🔗 *Numéro de référence:* #{account_request.pk}

Site Web: {account_request.website if account_request.website else 'N/A'}
Instagram: {account_request.instagram if account_request.instagram else 'N/A'}

Merci pour votre confiance! ✨
        """
    return message.strip()


def redirect_to_whatsapp(message, request_id):
    """Redirect to WhatsApp Web with message"""
    # Clean phone number (remove + for WhatsApp URL)
    phone = settings.WHATSAPP_NUMBER.replace('+', '')
    
    # Encode message for URL
    encoded_message = quote(message)
    
    # WhatsApp Web URL
    whatsapp_url = f"https://wa.me/{phone}?text={encoded_message}"
    
    return redirect(whatsapp_url)


# ============ Admin Dashboard (kept for admin only) ============

def dashboard(request):
    """Admin dashboard - not accessible to regular users"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    all_accounts = AccountRequest.objects.all()
    all_paypal = PayPalRequest.objects.all()
    all_perfectmoney = PerfectMoneyRequest.objects.all()
    
    context = {
        'accounts': all_accounts,
        'paypal': all_paypal,
        'perfectmoney': all_perfectmoney,
        'total_requests': len(all_accounts) + len(all_paypal) + len(all_perfectmoney),
    }
    
    return render(request, 'dashboard.html', context)


def request_detail(request, pk, service='account'):
    """View details of a specific request"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    if service == 'paypal':
        account_request = get_object_or_404(PayPalRequest, pk=pk)
    elif service == 'perfectmoney':
        account_request = get_object_or_404(PerfectMoneyRequest, pk=pk)
    else:
        account_request = get_object_or_404(AccountRequest, pk=pk)
    
    return render(request, 'request_detail.html', {'account': account_request, 'service': service})
