from __future__ import annotations

from typing import Any


class TicketAlgoError(Exception):
    """Base SDK exception."""


class TicketAlgoAPIError(TicketAlgoError):
    """Raised when TicketAlgo API returns HTTP error status."""

    def __init__(self, status_code: int, message: str, payload: Any = None):
        self.status_code = int(status_code)
        self.message = str(message)
        self.payload = payload
        super().__init__(f"[{self.status_code}] {self.message}")
