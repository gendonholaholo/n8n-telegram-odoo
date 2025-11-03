"""Attendance management workflows."""

from datetime import datetime
from typing import Any

from odoo_telegram.core.logging import get_logger
from odoo_telegram.integrations.odoo_client import OdooClient

logger = get_logger(__name__)


class AttendanceWorkflow:
    """Workflow for managing employee attendance."""

    def __init__(self, odoo_client: OdooClient) -> None:
        """Initialize attendance workflow.

        Args:
            odoo_client: Odoo integration client
        """
        self.odoo_client = odoo_client

    def check_in(self, employee_id: int) -> dict[str, Any]:
        """Record employee check-in.

        Args:
            employee_id: Odoo employee ID

        Returns:
            Attendance record details
        """
        try:
            attendance_id = self.odoo_client.create(
                "hr.attendance",
                {"employee_id": employee_id, "check_in": datetime.now().isoformat()},
            )

            logger.info("Check-in recorded", employee_id=employee_id, attendance_id=attendance_id)

            return {
                "status": "success",
                "attendance_id": attendance_id,
                "timestamp": datetime.now().isoformat(),
                "action": "check_in",
            }

        except Exception as e:
            logger.error("Check-in failed", employee_id=employee_id, error=str(e))
            raise

    def check_out(self, employee_id: int) -> dict[str, Any]:
        """Record employee check-out.

        Args:
            employee_id: Odoo employee ID

        Returns:
            Attendance record details
        """
        try:
            open_attendance = self.odoo_client.search_read(
                "hr.attendance",
                [("employee_id", "=", employee_id), ("check_out", "=", False)],
                fields=["id"],
                limit=1,
            )

            if not open_attendance:
                return {"status": "error", "message": "No open attendance found"}

            attendance_id = open_attendance[0]["id"]
            self.odoo_client.write(
                "hr.attendance", attendance_id, {"check_out": datetime.now().isoformat()}
            )

            logger.info("Check-out recorded", employee_id=employee_id, attendance_id=attendance_id)

            return {
                "status": "success",
                "attendance_id": attendance_id,
                "timestamp": datetime.now().isoformat(),
                "action": "check_out",
            }

        except Exception as e:
            logger.error("Check-out failed", employee_id=employee_id, error=str(e))
            raise

    def get_attendance_summary(self, employee_id: int, days: int = 7) -> list[dict[str, Any]]:
        """Get attendance summary for an employee.

        Args:
            employee_id: Odoo employee ID
            days: Number of days to retrieve

        Returns:
            List of attendance records
        """
        records = self.odoo_client.search_read(
            "hr.attendance",
            [("employee_id", "=", employee_id)],
            fields=["check_in", "check_out", "worked_hours"],
            limit=days,
        )

        return records
