import requests
import json
from datetime import datetime
from utils.cache import load_cache, save_cache

class CurrencyManager:
    def __init__(self):
        self.currency_rates = {}
        self.crypto_rates = {}
        self.last_update = None
        self.load_rates()
    
    def load_rates(self):
        """Load rates from cache or fetch fresh ones"""
        cache = load_cache()
        if cache:
            self.currency_rates = cache.get('currency_rates', {})
            self.crypto_rates = cache.get('crypto_rates', {})
            self.last_update = cache.get('last_update')
        
        # Fetch fresh rates in background
        self.fetch_rates()
    
    def fetch_rates(self):
        """Fetch fresh rates from APIs"""
        try:
            self.fetch_currency_rates()
            self.fetch_crypto_rates()
            self.last_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_cache({
                'currency_rates': self.currency_rates,
                'crypto_rates': self.crypto_rates,
                'last_update': self.last_update
            })
        except Exception as e:
            # Silently fail - we'll use cached rates
            pass
    
    def fetch_currency_rates(self):
        """Fetch fiat currency rates"""
        response = requests.get("https://open.er-api.com/v6/latest/USD")
        if response.status_code == 200:
            data = response.json()
            if data.get("result") == "success":
                self.currency_rates = data["rates"]
    
    def fetch_crypto_rates(self):
        """Fetch cryptocurrency rates"""
        crypto_ids = {
            "BTC": "bitcoin",
            "ETH": "ethereum",
            "BNB": "binancecoin",
            "SOL": "solana",
            "Doge": "dogecoin"
        }
        
        crypto_list = ",".join(crypto_ids.values())
        response = requests.get(
            f"https://api.coingecko.com/api/v3/simple/price?ids={crypto_list}&vs_currencies=usd"
        )
        
        if response.status_code == 200:
            data = response.json()
            self.crypto_rates = {
                symbol: data[id]["usd"]
                for symbol, id in crypto_ids.items()
                if id in data and "usd" in data[id]
            }
    
    def convert_currency(self, value, from_currency, to_currency):
        if not self.currency_rates:
            raise ValueError("Currency rates not available")
        
        # Direct USD conversion
        if from_currency == "USD" and to_currency in self.currency_rates:
            return value * self.currency_rates[to_currency]
        elif to_currency == "USD" and from_currency in self.currency_rates:
            return value / self.currency_rates[from_currency]
        
        # Cross-currency conversion
        if from_currency in self.currency_rates and to_currency in self.currency_rates:
            usd_value = value / self.currency_rates[from_currency]
            return usd_value * self.currency_rates[to_currency]
        
        raise ValueError(f"Unsupported currency conversion: {from_currency} to {to_currency}")
    
    def convert_crypto(self, value, from_crypto, to_currency):
        if not self.crypto_rates:
            raise ValueError("Crypto rates not available")
        
        if from_crypto in self.crypto_rates and to_currency == "USD":
            return value * self.crypto_rates[from_crypto]
        elif to_currency in self.crypto_rates and from_crypto == "USD":
            return value / self.crypto_rates[to_currency]
        
        raise ValueError(f"Unsupported crypto conversion: {from_crypto} to {to_currency}")