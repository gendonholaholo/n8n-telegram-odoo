"""n8n integration client for workflow automation."""

from typing import Any

import httpx

from odoo_telegram.core.config import Settings
from odoo_telegram.core.logging import get_logger

logger = get_logger(__name__)


class N8nClient:
    """Client for interacting with n8n workflow automation."""

    def __init__(self, settings: Settings) -> None:
        """Initialize n8n client.

        Args:
            settings: Application settings containing n8n configuration
        """
        self.settings = settings
        self.base_url = settings.n8n_webhook_url
        self.api_key = settings.n8n_api_key.get_secret_value()

    async def trigger_workflow(self, workflow_path: str, data: dict[str, Any]) -> dict[str, Any]:
        """Trigger an n8n workflow via webhook.

        Args:
            workflow_path: Webhook path for the workflow
            data: Data to send to the workflow

        Returns:
            Response from the workflow execution
        """
        url = f"{self.base_url}/{workflow_path}"

        headers = {"X-N8N-API-KEY": self.api_key, "Content-Type": "application/json"}

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(url, json=data, headers=headers, timeout=30.0)
                response.raise_for_status()

                logger.info("Workflow triggered successfully", workflow=workflow_path)
                return response.json()

        except httpx.HTTPError as e:
            logger.error("Failed to trigger workflow", workflow=workflow_path, error=str(e))
            raise

    async def send_notification(
        self, chat_id: int, message: str, parse_mode: str = "HTML"
    ) -> dict[str, Any]:
        """Send notification via n8n Telegram workflow.

        Args:
            chat_id: Telegram chat ID
            message: Message to send
            parse_mode: Message parse mode (HTML, Markdown, etc.)

        Returns:
            Response from notification send
        """
        return await self.trigger_workflow(
            "telegram-notification",
            {"chat_id": chat_id, "message": message, "parse_mode": parse_mode},
        )

    async def process_approval(
        self, approval_type: str, approval_data: dict[str, Any]
    ) -> dict[str, Any]:
        """Process approval workflow in n8n.

        Args:
            approval_type: Type of approval (leave, purchase, etc.)
            approval_data: Approval data including requester, details, etc.

        Returns:
            Response from approval workflow
        """
        return await self.trigger_workflow(
            f"approval-{approval_type}", {"type": approval_type, "data": approval_data}
        )

    async def check_inventory_levels(self, product_ids: list[int] | None = None) -> dict[str, Any]:
        """Trigger inventory level check workflow.

        Args:
            product_ids: Optional list of product IDs to check (None for all)

        Returns:
            Inventory level status
        """
        return await self.trigger_workflow("inventory-check", {"product_ids": product_ids or []})
