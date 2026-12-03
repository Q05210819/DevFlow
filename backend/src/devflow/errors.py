"""Public error contract shared by API handlers and later services."""

from datetime import datetime

RETRYABLE_ERROR_CODES = frozenset(
    {
        "github_rate_limited",
        "github_unavailable",
        "attempt_timeout",
        "workspace_busy",
        # Milvus/model unavailability is transient and leaves a resumable
        # version-scoped build; it must not burn the attempt budget as terminal.
        "service_unavailable",
    }
)


class AppError(Exception):
    def __init__(
        self,
        code: str,
        status: int,
        message: str,
        retry_at: datetime | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.status = status
        self.message = message
        self.retry_at = retry_at
