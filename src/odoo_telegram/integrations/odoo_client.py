"""Odoo integration client using OdooRPC."""

from typing import Any

import odoorpc

from odoo_telegram.core.config import Settings
from odoo_telegram.core.logging import get_logger

logger = get_logger(__name__)


class OdooClient:
    """Client for interacting with Odoo ERP system."""

    def __init__(self, settings: Settings) -> None:
        """Initialize Odoo client.

        Args:
            settings: Application settings containing Odoo credentials
        """
        self.settings = settings
        self._client: odoorpc.ODOO | None = None

    def connect(self) -> None:
        """Establish connection to Odoo instance."""
        try:
            url = self.settings.odoo_url.replace("http://", "").replace("https://", "")
            host = url.split(":")[0] if ":" in url else url
            protocol = "jsonrpc+ssl" if "https://" in self.settings.odoo_url else "jsonrpc"
            port = 443 if protocol == "jsonrpc+ssl" else 8069

            logger.info("Connecting to Odoo", host=host, protocol=protocol)

            self._client = odoorpc.ODOO(host, protocol=protocol, port=port)
            self._client.login(
                self.settings.odoo_database,
                self.settings.odoo_username,
                self.settings.odoo_password.get_secret_value(),
            )

            logger.info("Successfully connected to Odoo", user=self.settings.odoo_username)

        except Exception as e:
            logger.error("Failed to connect to Odoo", error=str(e))
            raise

    @property
    def client(self) -> odoorpc.ODOO:
        """Get the Odoo client instance.

        Returns:
            The connected Odoo client

        Raises:
            RuntimeError: If client is not connected
        """
        if self._client is None:
            raise RuntimeError("Odoo client not connected. Call connect() first.")
        return self._client

    def search_read(
        self, model: str, domain: list[Any], fields: list[str] | None = None, limit: int = 100
    ) -> list[dict[str, Any]]:
        """Search and read records from Odoo model.

        Args:
            model: Odoo model name (e.g., 'hr.employee')
            domain: Search domain criteria
            fields: Fields to retrieve (None for all)
            limit: Maximum number of records to return

        Returns:
            List of record dictionaries
        """
        return self.client.env[model].search_read(domain, fields=fields, limit=limit)

    def create(self, model: str, values: dict[str, Any]) -> int:
        """Create a new record in Odoo.

        Args:
            model: Odoo model name
            values: Field values for the new record

        Returns:
            ID of the created record
        """
        return self.client.env[model].create(values)

    def write(self, model: str, record_id: int, values: dict[str, Any]) -> bool:
        """Update an existing record in Odoo.

        Args:
            model: Odoo model name
            record_id: ID of the record to update
            values: Field values to update

        Returns:
            True if successful
        """
        return self.client.env[model].write([record_id], values)

    def execute_kw(self, model: str, method: str, args: list[Any]) -> Any:
        """Execute a custom method on an Odoo model.

        Args:
            model: Odoo model name
            method: Method name to execute
            args: Method arguments

        Returns:
            Method execution result
        """
        return self.client.env[model].execute_kw(method, args)
