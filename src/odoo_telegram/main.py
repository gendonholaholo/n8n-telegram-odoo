"""Main application entry point."""

import asyncio
import signal
import sys

from odoo_telegram.core.config import get_settings
from odoo_telegram.core.logging import get_logger, setup_logging
from odoo_telegram.handlers.telegram_bot import TelegramBot
from odoo_telegram.integrations.n8n_client import N8nClient
from odoo_telegram.integrations.odoo_client import OdooClient

logger = get_logger(__name__)


class Application:
    """Main application orchestrator."""

    def __init__(self) -> None:
        """Initialize application components."""
        self.settings = get_settings()
        setup_logging(self.settings.log_level)

        self.odoo_client = OdooClient(self.settings)
        self.n8n_client = N8nClient(self.settings)
        self.telegram_bot = TelegramBot(self.settings, self.odoo_client, self.n8n_client)

        self._running = False

    async def start(self) -> None:
        """Start all application components."""
        try:
            logger.info("Starting Odoo Telegram Automation Platform")

            logger.info("Connecting to Odoo", url=self.settings.odoo_url)
            self.odoo_client.connect()

            logger.info("Starting Telegram bot")
            await self.telegram_bot.start()

            self._running = True
            logger.info("Application started successfully")

        except Exception as e:
            logger.error("Failed to start application", error=str(e))
            raise

    async def stop(self) -> None:
        """Stop all application components."""
        if not self._running:
            return

        logger.info("Stopping application")

        try:
            await self.telegram_bot.stop()
            logger.info("Application stopped successfully")

        except Exception as e:
            logger.error("Error during shutdown", error=str(e))

        finally:
            self._running = False

    async def run(self) -> None:
        """Run the application until interrupted."""
        await self.start()

        try:
            while self._running:
                await asyncio.sleep(1)

        except (KeyboardInterrupt, SystemExit):
            logger.info("Received shutdown signal")

        finally:
            await self.stop()


def handle_signal(signum: int, _frame: object) -> None:
    """Handle system signals for graceful shutdown.

    Args:
        signum: Signal number
        _frame: Current stack frame (unused)
    """
    logger.info("Received signal", signal=signum)
    sys.exit(0)


async def main() -> None:
    """Application main entry point."""
    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)

    app = Application()

    try:
        await app.run()

    except Exception as e:
        logger.error("Application error", error=str(e))
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
