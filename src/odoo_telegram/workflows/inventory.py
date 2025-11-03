"""Inventory monitoring workflows."""

from typing import Any

from odoo_telegram.core.logging import get_logger
from odoo_telegram.integrations.odoo_client import OdooClient

logger = get_logger(__name__)


class InventoryWorkflow:
    """Workflow for monitoring inventory levels."""

    def __init__(self, odoo_client: OdooClient) -> None:
        """Initialize inventory workflow.

        Args:
            odoo_client: Odoo integration client
        """
        self.odoo_client = odoo_client

    def check_stock_levels(
        self, product_ids: list[int] | None = None, min_threshold: float = 10.0
    ) -> list[dict[str, Any]]:
        """Check stock levels for products.

        Args:
            product_ids: List of product IDs to check (None for all)
            min_threshold: Minimum quantity threshold for alerts

        Returns:
            List of products with stock information
        """
        domain: list[tuple[str, str, str] | tuple[str, str, list[int]]] = [
            ("type", "=", "product")
        ]

        if product_ids:
            domain.append(("id", "in", product_ids))

        products = self.odoo_client.search_read(
            "product.product",
            domain,
            fields=["name", "qty_available", "virtual_available", "uom_id"],
            limit=100,
        )

        low_stock_products = []

        for product in products:
            if product["qty_available"] <= min_threshold:
                low_stock_products.append(
                    {
                        "id": product["id"],
                        "name": product["name"],
                        "available": product["qty_available"],
                        "virtual": product["virtual_available"],
                        "alert": product["qty_available"] <= min_threshold,
                    }
                )

        logger.info(
            "Stock levels checked", total_products=len(products), alerts=len(low_stock_products)
        )

        return low_stock_products

    def get_product_stock(self, product_name: str) -> list[dict[str, Any]]:
        """Get stock information for a specific product.

        Args:
            product_name: Product name to search

        Returns:
            List of matching products with stock info
        """
        products = self.odoo_client.search_read(
            "product.product",
            [("name", "ilike", product_name), ("type", "=", "product")],
            fields=["name", "qty_available", "virtual_available", "incoming_qty", "outgoing_qty"],
            limit=10,
        )

        return [
            {
                "id": p["id"],
                "name": p["name"],
                "available": p["qty_available"],
                "virtual": p["virtual_available"],
                "incoming": p["incoming_qty"],
                "outgoing": p["outgoing_qty"],
            }
            for p in products
        ]

    def get_stock_moves(self, product_id: int, limit: int = 10) -> list[dict[str, Any]]:
        """Get recent stock movements for a product.

        Args:
            product_id: Product ID
            limit: Maximum number of moves to retrieve

        Returns:
            List of stock moves
        """
        moves = self.odoo_client.search_read(
            "stock.move",
            [("product_id", "=", product_id), ("state", "=", "done")],
            fields=["name", "product_qty", "date", "location_id", "location_dest_id"],
            limit=limit,
        )

        return moves
