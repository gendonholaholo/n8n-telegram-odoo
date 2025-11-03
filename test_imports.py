"""Test all module imports."""

import sys

print("Testing module imports...")
print()

try:
    print("1. Testing core modules...")
    from odoo_telegram.core.config import get_settings, Settings
    from odoo_telegram.core.logging import get_logger, setup_logging
    print("   ✓ Core modules imported successfully")
except Exception as e:
    print(f"   ✗ Core module import failed: {e}")
    sys.exit(1)

try:
    print("2. Testing integration modules...")
    from odoo_telegram.integrations.odoo_client import OdooClient
    from odoo_telegram.integrations.n8n_client import N8nClient
    print("   ✓ Integration modules imported successfully")
except Exception as e:
    print(f"   ✗ Integration module import failed: {e}")
    sys.exit(1)

try:
    print("3. Testing handler modules...")
    from odoo_telegram.handlers.telegram_bot import TelegramBot
    print("   ✓ Handler modules imported successfully")
except Exception as e:
    print(f"   ✗ Handler module import failed: {e}")
    sys.exit(1)

try:
    print("4. Testing workflow modules...")
    from odoo_telegram.workflows.attendance import AttendanceWorkflow
    from odoo_telegram.workflows.leave import LeaveWorkflow
    from odoo_telegram.workflows.purchase import PurchaseWorkflow
    from odoo_telegram.workflows.inventory import InventoryWorkflow
    print("   ✓ Workflow modules imported successfully")
except Exception as e:
    print(f"   ✗ Workflow module import failed: {e}")
    sys.exit(1)

try:
    print("5. Testing main application module...")
    from odoo_telegram.main import Application
    print("   ✓ Main application module imported successfully")
except Exception as e:
    print(f"   ✗ Main module import failed: {e}")
    sys.exit(1)

try:
    print("6. Testing configuration initialization...")
    settings = get_settings()
    print(f"   ✓ Settings loaded: {settings.environment} environment")
except Exception as e:
    print(f"   ✗ Configuration initialization failed: {e}")
    sys.exit(1)

try:
    print("7. Testing logging initialization...")
    setup_logging("INFO")
    logger = get_logger(__name__)
    logger.info("Test log message")
    print("   ✓ Logging system initialized successfully")
except Exception as e:
    print(f"   ✗ Logging initialization failed: {e}")
    sys.exit(1)

print()
print("=" * 60)
print("✓ All module imports and basic initialization successful!")
print("=" * 60)
