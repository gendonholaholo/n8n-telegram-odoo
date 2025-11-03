"""Telegram bot handlers for user interaction."""

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

from odoo_telegram.core.config import Settings
from odoo_telegram.core.logging import get_logger
from odoo_telegram.integrations.n8n_client import N8nClient
from odoo_telegram.integrations.odoo_client import OdooClient

logger = get_logger(__name__)


class TelegramBot:
    """Telegram bot for business automation."""

    def __init__(self, settings: Settings, odoo_client: OdooClient, n8n_client: N8nClient) -> None:
        """Initialize Telegram bot.

        Args:
            settings: Application settings
            odoo_client: Odoo integration client
            n8n_client: n8n integration client
        """
        self.settings = settings
        self.odoo_client = odoo_client
        self.n8n_client = n8n_client
        self.app = (
            Application.builder().token(settings.telegram_bot_token.get_secret_value()).build()
        )

    async def start_command(self, update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle /start command.

        Args:
            update: Telegram update object
            _context: Callback context (unused)
        """
        if not update.message or not update.effective_user:
            return

        user = update.effective_user
        welcome_message = f"""
Welcome {user.first_name}!

I'm your Business Automation Assistant. I can help you with:

/attendance - Clock in/out
/leave - Request leave
/leave_status - Check leave requests
/inventory - Check inventory levels
/purchase - Create purchase request
/help - Show available commands

What would you like to do?
        """
        await update.message.reply_text(welcome_message.strip())
        logger.info("User started bot", user_id=user.id, username=user.username)

    async def help_command(self, update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle /help command.

        Args:
            update: Telegram update object
            _context: Callback context (unused)
        """
        if not update.message:
            return

        help_text = """
Available Commands:

<b>Attendance Management</b>
/attendance - Clock in/out for the day

<b>Leave Management</b>
/leave - Request time off
/leave_status - Check your leave requests

<b>Inventory</b>
/inventory [product_name] - Check stock levels

<b>Purchasing</b>
/purchase - Create a purchase request

<b>General</b>
/help - Show this help message
        """
        await update.message.reply_text(help_text.strip(), parse_mode="HTML")

    async def attendance_command(self, update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle /attendance command.

        Args:
            update: Telegram update object
            _context: Callback context (unused)
        """
        if not update.message or not update.effective_user:
            return

        user = update.effective_user

        try:
            await update.message.reply_text("Processing attendance...")

            result = await self.n8n_client.trigger_workflow(
                "attendance-checkin", {"user_id": user.id, "username": user.username}
            )

            await update.message.reply_text(
                f"Attendance recorded successfully!\nTime: {result.get('timestamp', 'N/A')}"
            )
            logger.info("Attendance recorded", user_id=user.id)

        except Exception as e:
            logger.error("Attendance command failed", user_id=user.id, error=str(e))
            await update.message.reply_text(
                "Sorry, there was an error processing your attendance. Please try again."
            )

    async def inventory_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle /inventory command.

        Args:
            update: Telegram update object
            context: Callback context
        """
        if not update.message:
            return

        try:
            product_name = " ".join(context.args) if context.args else None

            if product_name:
                products = self.odoo_client.search_read(
                    "product.product",
                    [("name", "ilike", product_name)],
                    fields=["name", "qty_available"],
                    limit=5,
                )

                if not products:
                    await update.message.reply_text(f"No products found matching '{product_name}'")
                    return

                response = "<b>Inventory Levels:</b>\n\n"
                for product in products:
                    response += f"<b>{product['name']}</b>\n"
                    response += f"Available: {product['qty_available']} units\n\n"

                await update.message.reply_text(response, parse_mode="HTML")
            else:
                await update.message.reply_text(
                    "Please specify a product name:\n/inventory [product_name]"
                )

        except Exception as e:
            logger.error("Inventory command failed", error=str(e))
            await update.message.reply_text(
                "Sorry, there was an error checking inventory. Please try again."
            )

    def setup_handlers(self) -> None:
        """Register all command handlers."""
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("attendance", self.attendance_command))
        self.app.add_handler(CommandHandler("inventory", self.inventory_command))

        logger.info("Telegram bot handlers registered")

    async def start(self) -> None:
        """Start the Telegram bot."""
        self.setup_handlers()
        logger.info("Starting Telegram bot")
        await self.app.initialize()
        await self.app.start()

        if self.app.updater:
            await self.app.updater.start_polling()

    async def stop(self) -> None:
        """Stop the Telegram bot."""
        logger.info("Stopping Telegram bot")

        if self.app.updater:
            await self.app.updater.stop()

        await self.app.stop()
        await self.app.shutdown()
