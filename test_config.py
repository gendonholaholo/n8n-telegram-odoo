"""Test configuration loading."""

from odoo_telegram.core.config import get_settings

try:
    settings = get_settings()
    print("✓ Configuration loaded successfully")
    print(f"  - Odoo URL: {settings.odoo_url}")
    print(f"  - Odoo Database: {settings.odoo_database}")
    print(f"  - Odoo Username: {settings.odoo_username}")
    print(f"  - Telegram Bot Token: {'*' * 10}...{settings.telegram_bot_token.get_secret_value()[-4:]}")
    print(f"  - n8n Webhook URL: {settings.n8n_webhook_url}")
    print(f"  - Log Level: {settings.log_level}")
    print(f"  - Environment: {settings.environment}")
    print("\n✓ All required environment variables are present")
except Exception as e:
    print(f"✗ Configuration error: {e}")
    exit(1)
