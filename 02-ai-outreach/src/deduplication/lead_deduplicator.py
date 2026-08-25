# lead_deduplicator.py

"""
lead_deduplicator.py

Reference implementation of the
Duplicate Prevention layer.

Responsible for:

- Email matching
- Campaign matching
- Processing log validation
- Duplicate prevention

This module ensures that a lead
is processed only once per campaign.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from typing import Any


# =====================================================
# LEAD DEDUPLICATOR
# =====================================================

class LeadDeduplicator:
    """
    Prevents duplicate outreach
    processing.
    """

    def __init__(
        self,
        processing_logs: list[dict[str, Any]]
    ):
        self.processing_logs = (
            processing_logs
        )

    # -------------------------------------------------
    # EMAIL NORMALIZATION
    # -------------------------------------------------

    def normalize_email(
        self,
        email: str
    ) -> str:
        """
        Standardize email format.
        """

        if not email:
            return ""

        return (
            email
            .strip()
            .lower()
        )

    # -------------------------------------------------
    # LOG LOOKUP
    # -------------------------------------------------

    def find_existing_record(
        self,
        email: str,
        campaign_id: str
    ) -> dict[str, Any] | None:
        """
        Search processing logs
        for existing record.
        """

        normalized_email = (
            self.normalize_email(
                email
            )
        )

        for log in self.processing_logs:

            if (

                self.normalize_email(
                    log.get(
                        "email",
                        ""
                    )
                )

                == normalized_email

                and

                log.get(
                    "campaign_id"
                )

                == campaign_id

            ):

                return log

        return None

    # -------------------------------------------------
    # DUPLICATE CHECK
    # -------------------------------------------------

    def is_duplicate(
        self,
        lead: dict[str, Any],
        campaign_id: str
    ) -> bool:
        """
        Determine whether the lead
        has already been processed.
        """

        existing_record = (

            self.find_existing_record(

                lead.get(
                    "email"
                ),

                campaign_id

            )

        )

        return (
            existing_record
            is not None
        )

    # -------------------------------------------------
    # VALIDATION
    # -------------------------------------------------

    def validate_input(
        self,
        lead: dict[str, Any],
        campaign_id: str
    ) -> bool:
        """
        Validate duplicate
        detection inputs.
        """

        return all([

            lead.get("email"),

            campaign_id

        ])

    # -------------------------------------------------
    # DUPLICATE LOG
    # -------------------------------------------------

    def build_duplicate_log(
        self,
        lead: dict[str, Any],
        campaign_id: str
    ) -> dict[str, Any]:
        """
        Generate duplicate
        detection log.
        """

        return {

            "status":
                "duplicate_detected",

            "email":
                lead.get(
                    "email"
                ),

            "campaign_id":
                campaign_id,

            "action":
                "processing_stopped"

        }

    # -------------------------------------------------
    # MAIN WORKFLOW
    # -------------------------------------------------

    def check(
        self,
        lead: dict[str, Any],
        campaign_id: str
    ) -> dict[str, Any]:
        """
        Execute duplicate
        prevention workflow.
        """

        if not self.validate_input(
            lead,
            campaign_id
        ):
            raise ValueError(
                "Invalid duplicate check input."
            )

        duplicate = self.is_duplicate(
            lead,
            campaign_id
        )

        return {

            "is_duplicate":
                duplicate,

            "log":
                self.build_duplicate_log(
                    lead,
                    campaign_id
                )

                if duplicate

                else None

        }


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    processing_logs = [

        {
            "email":
                "alex@example.com",

            "campaign_id":
                "campaign_example_us",

            "status":
                "processed"
        }

    ]

    lead = {

        "email":
            "alex@example.com"

    }

    deduplicator = (
        LeadDeduplicator(
            processing_logs
        )
    )

    result = deduplicator.check(

        lead,

        "cmp_us"

    )

    print(result)
