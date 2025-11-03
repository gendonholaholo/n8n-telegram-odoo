"""Purchase request workflows."""

from typing import Any

from odoo_telegram.core.logging import get_logger
from odoo_telegram.integrations.odoo_client import OdooClient

logger = get_logger(__name__)


class PurchaseWorkflow:
    """Workflow for managing purchase requests."""

    def __init__(self, odoo_client: OdooClient) -> None:
        """Initialize purchase workflow.

        Args:
            odoo_client: Odoo integration client
        """
        self.odoo_client = odoo_client

    def create_purchase_request(
        self,
        product_id: int,
        quantity: float,
        requester_id: int,
        description: str = "",
    ) -> dict[str, Any]:
        """Create a new purchase request.

        Args:
            product_id: Product ID from Odoo
            quantity: Quantity to purchase
            requester_id: Employee ID requesting the purchase
            description: Additional description

        Returns:
            Purchase request details
        """
        try:
            product = self.odoo_client.search_read(
                "product.product", [("id", "=", product_id)], fields=["name", "uom_id"], limit=1
            )

            if not product:
                return {"status": "error", "message": "Product not found"}

            purchase_id = self.odoo_client.create(
                "purchase.order",
                {
                    "partner_id": 1,
                    "user_id": requester_id,
                    "order_line": [
                        (
                            0,
                            0,
                            {
                                "product_id": product_id,
                                "product_qty": quantity,
                                "name": description or product[0]["name"],
                            },
                        )
                    ],
                },
            )

            logger.info(
                "Purchase request created",
                product_id=product_id,
                purchase_id=purchase_id,
                requester_id=requester_id,
            )

            return {
                "status": "success",
                "purchase_id": purchase_id,
                "product_name": product[0]["name"],
                "quantity": quantity,
                "state": "draft",
            }

        except Exception as e:
            logger.error("Purchase request creation failed", error=str(e))
            raise

    def get_purchase_requests(self, user_id: int) -> list[dict[str, Any]]:
        """Get all purchase requests created by a user.

        Args:
            user_id: User ID

        Returns:
            List of purchase orders
        """
        return self.odoo_client.search_read(
            "purchase.order",
            [("user_id", "=", user_id)],
            fields=["name", "partner_id", "state", "amount_total", "date_order"],
            limit=20,
        )

    def approve_purchase(self, purchase_id: int, approver_id: int) -> dict[str, Any]:
        """Approve a purchase request.

        Args:
            purchase_id: Purchase order ID
            approver_id: Approver user ID

        Returns:
            Updated purchase status
        """
        try:
            self.odoo_client.execute_kw("purchase.order", "button_confirm", [[purchase_id]])

            logger.info("Purchase approved", purchase_id=purchase_id, approver_id=approver_id)

            return {"status": "success", "purchase_id": purchase_id, "state": "purchase"}

        except Exception as e:
            logger.error("Purchase approval failed", purchase_id=purchase_id, error=str(e))
            raise

    def reject_purchase(self, purchase_id: int, approver_id: int) -> dict[str, Any]:
        """Reject a purchase request.

        Args:
            purchase_id: Purchase order ID
            approver_id: Approver user ID

        Returns:
            Updated purchase status
        """
        try:
            self.odoo_client.execute_kw("purchase.order", "button_cancel", [[purchase_id]])

            logger.info("Purchase rejected", purchase_id=purchase_id, approver_id=approver_id)

            return {"status": "success", "purchase_id": purchase_id, "state": "cancel"}

        except Exception as e:
            logger.error("Purchase rejection failed", purchase_id=purchase_id, error=str(e))
            raise
