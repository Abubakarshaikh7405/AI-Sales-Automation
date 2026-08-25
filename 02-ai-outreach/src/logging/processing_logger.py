# processing_logger.py

"""
processing_logger.py

Reference implementation of the
Logging System layer.

Responsible for:

- Event logging
- Success tracking
- Failure tracking
- Duplicate tracking
- Execution history

This module maintains operational
visibility across the AI Outreach System.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from datetime import datetime, timezone
from typing import Any


# =====================================================
# PROCESSING LOGGER
# =====================================================

class ProcessingLogger:
    """
    Records workflow execution events.
    """

    def __init__(self):
        self.logs: list[dict[str, Any]] = []

    # -------------------------------------------------
    # BASE LOG STRUCTURE
    # -------------------------------------------------

    def create_log(
        self,
        status: str,
        message: str,
        metadata: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """
        Create standardized log entry.
        """

        return {

            "status":
                status,

            "message":
                message,

            "timestamp":
                datetime.now(timezone.utc).isoformat(),

            "metadata":
                metadata or {}

        }

    # -------------------------------------------------
    # SUCCESS LOG
    # -------------------------------------------------

    def log_success(
        self,
        email: str,
        campaign_id: str,
        lead_id: str
    ) -> dict[str, Any]:
        """
        Record successful deployment.
        """

        log = self.create_log(

            status="processed",

            message=(
                "Lead successfully deployed."
            ),

            metadata={

                "email":
                    email,

                "campaign_id":
                    campaign_id,

                "lead_id":
                    lead_id

            }

        )

        self.logs.append(log)

        return log

    # -------------------------------------------------
    # DUPLICATE LOG
    # -------------------------------------------------

    def log_duplicate(
        self,
        email: str,
        campaign_id: str
    ) -> dict[str, Any]:
        """
        Record duplicate detection.
        """

        log = self.create_log(

            status="duplicate_detected",

            message=(
                "Duplicate lead detected."
            ),

            metadata={

                "email":
                    email,

                "campaign_id":
                    campaign_id

            }

        )

        self.logs.append(log)

        return log

    # -------------------------------------------------
    # VALIDATION FAILURE
    # -------------------------------------------------

    def log_validation_failure(
        self,
        reason: str
    ) -> dict[str, Any]:
        """
        Record validation failure.
        """

        log = self.create_log(

            status="validation_failed",

            message=reason

        )

        self.logs.append(log)

        return log

    # -------------------------------------------------
    # DEPLOYMENT FAILURE
    # -------------------------------------------------

    def log_deployment_failure(
        self,
        campaign_id: str,
        error: str
    ) -> dict[str, Any]:
        """
        Record deployment failure.
        """

        log = self.create_log(

            status="deployment_failed",

            message=error,

            metadata={

                "campaign_id":
                    campaign_id

            }

        )

        self.logs.append(log)

        return log

    # -------------------------------------------------
    # RETRIEVE LOGS
    # -------------------------------------------------

    def get_logs(
        self
    ) -> list[dict[str, Any]]:
        """
        Return execution history.
        """

        return self.logs

    # -------------------------------------------------
    # EXECUTION SUMMARY
    # -------------------------------------------------

    def build_summary(
        self
    ) -> dict[str, Any]:
        """
        Generate workflow statistics.
        """

        return {

            "total_events":
                len(self.logs),

            "processed":
                len([

                    log

                    for log
                    in self.logs

                    if log["status"]
                    == "processed"

                ]),

            "duplicates":
                len([

                    log

                    for log
                    in self.logs

                    if log["status"]
                    == "duplicate_detected"

                ]),

            "failures":
                len([

                    log

                    for log
                    in self.logs

                    if "failed"
                    in log["status"]

                ])

        }


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    logger = (
        ProcessingLogger()
    )

    logger.log_success(

        email="alex@example.com",

        campaign_id="cmp_us",

        lead_id="lead_123"

    )

    logger.log_duplicate(

        email="jane@acme.com",

        campaign_id="cmp_us"

    )

    logger.log_validation_failure(

        "Missing email address"

    )

    print(
        logger.get_logs()
    )

    print(
        logger.build_summary()
    )
