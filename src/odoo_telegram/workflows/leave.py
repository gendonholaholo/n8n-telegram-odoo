"""Leave management workflows."""

from typing import Any

from odoo_telegram.core.logging import get_logger
from odoo_telegram.integrations.odoo_client import OdooClient

logger = get_logger(__name__)


class LeaveWorkflow:
    """Workflow for managing employee leave requests."""

    def __init__(self, odoo_client: OdooClient) -> None:
        """Initialize leave workflow.

        Args:
            odoo_client: Odoo integration client
        """
        self.odoo_client = odoo_client

    def create_leave_request(
        self, employee_id: int, date_from: str, date_to: str, leave_type_id: int, reason: str = ""
    ) -> dict[str, Any]:
        """Create a new leave request.

        Args:
            employee_id: Odoo employee ID
            date_from: Start date (ISO format)
            date_to: End date (ISO format)
            leave_type_id: Leave type ID from Odoo
            reason: Reason for leave

        Returns:
            Leave request details
        """
        try:
            leave_id = self.odoo_client.create(
                "hr.leave",
                {
                    "employee_id": employee_id,
                    "date_from": date_from,
                    "date_to": date_to,
                    "holiday_status_id": leave_type_id,
                    "name": reason or "Leave Request",
                    "request_date_from": date_from,
                    "request_date_to": date_to,
                },
            )

            logger.info("Leave request created", employee_id=employee_id, leave_id=leave_id)

            return {
                "status": "success",
                "leave_id": leave_id,
                "employee_id": employee_id,
                "date_from": date_from,
                "date_to": date_to,
                "state": "confirm",
            }

        except Exception as e:
            logger.error("Leave request creation failed", employee_id=employee_id, error=str(e))
            raise

    def get_leave_requests(self, employee_id: int) -> list[dict[str, Any]]:
        """Get all leave requests for an employee.

        Args:
            employee_id: Odoo employee ID

        Returns:
            List of leave requests
        """
        return self.odoo_client.search_read(
            "hr.leave",
            [("employee_id", "=", employee_id)],
            fields=["name", "date_from", "date_to", "state", "holiday_status_id"],
            limit=20,
        )

    def approve_leave(self, leave_id: int, approver_id: int) -> dict[str, Any]:
        """Approve a leave request.

        Args:
            leave_id: Leave request ID
            approver_id: Approver employee ID

        Returns:
            Updated leave status
        """
        try:
            self.odoo_client.write("hr.leave", leave_id, {"state": "validate"})

            logger.info("Leave approved", leave_id=leave_id, approver_id=approver_id)

            return {"status": "success", "leave_id": leave_id, "state": "approved"}

        except Exception as e:
            logger.error("Leave approval failed", leave_id=leave_id, error=str(e))
            raise

    def reject_leave(self, leave_id: int, approver_id: int, _reason: str = "") -> dict[str, Any]:
        """Reject a leave request.

        Args:
            leave_id: Leave request ID
            approver_id: Approver employee ID
            _reason: Rejection reason (unused, reserved for future use)

        Returns:
            Updated leave status
        """
        try:
            self.odoo_client.write("hr.leave", leave_id, {"state": "refuse"})

            logger.info("Leave rejected", leave_id=leave_id, approver_id=approver_id)

            return {"status": "success", "leave_id": leave_id, "state": "rejected"}

        except Exception as e:
            logger.error("Leave rejection failed", leave_id=leave_id, error=str(e))
            raise
