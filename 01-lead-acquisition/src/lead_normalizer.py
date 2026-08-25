# lead_normalizer.py

"""
lead_normalizer.py

Reference implementation of the
Lead Normalization layer.

Responsible for:

- Field standardization
- Structure flattening
- Value normalization
- Schema transformation

This module converts Apollo-specific
responses into a canonical lead schema
used throughout the platform.

Production implementation:
workflow/apollo-lead-acquisition.json
"""

from typing import Any
from datetime import datetime, timezone


# =====================================================
# LEAD NORMALIZER
# =====================================================

class LeadNormalizer:
    """
    Converts enriched prospect data into
    a standardized lead schema.
    """

    # -------------------------------------------------
    # VALUE NORMALIZATION
    # -------------------------------------------------

    def normalize_country(
        self,
        country: str
    ) -> str:
        """
        Standardize country names.
        """

        country_mapping = {

            "USA": "United States",

            "United States of America":
                "United States",

            "UK":
                "United Kingdom"

        }

        return (
            country_mapping.get(
                country,
                country
            )
        )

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
    # FIELD TRANSFORMATION
    # -------------------------------------------------

    def build_standard_schema(
        self,
        lead: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Transform Apollo data into
        platform schema.
        """

        return {

            # -------------------------
            # Prospect Information
            # -------------------------

            "person_id":
                lead.get("person_id"),

            "first_name":
                lead.get("first_name"),

            "last_name":
                lead.get("last_name"),

            "full_name":
                (
                    f"{lead.get('first_name', '')} "
                    f"{lead.get('last_name', '')}"
                ).strip(),

            "email":
                self.normalize_email(
                    lead.get("email")
                ),

            "job_title":
                lead.get("job_title"),

            "linkedin_url":
                lead.get("linkedin_url"),

            # -------------------------
            # Company Information
            # -------------------------

            "company_name":
                lead.get("company_name"),

            "website":
                lead.get("website"),

            "industry":
                lead.get("industry"),

            "employee_count":
                lead.get(
                    "employee_count"
                ),

            "revenue":
                lead.get("revenue"),

            # -------------------------
            # Location Information
            # -------------------------

            "country":
                self.normalize_country(
                    lead.get(
                        "country",
                        ""
                    )
                ),

            "city":
                lead.get("city"),

            # -------------------------
            # Metadata
            # -------------------------

            "source":
                "apollo",

            "enrichment_status":
                "completed",

            "captured_at":
                datetime.now(timezone.utc).isoformat()
        }

    # -------------------------------------------------
    # VALIDATION
    # -------------------------------------------------

    def validate_schema(
        self,
        lead: dict[str, Any]
    ) -> bool:
        """
        Verify minimum schema
        requirements.
        """

        required_fields = [

            "person_id",

            "first_name",

            "company_name"

        ]

        return all(
            lead.get(field)
            for field in required_fields
        )

    # -------------------------------------------------
    # MAIN NORMALIZATION FLOW
    # -------------------------------------------------

    def normalize(
        self,
        enriched_lead: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Execute complete
        normalization workflow.
        """

        normalized = (
            self.build_standard_schema(
                enriched_lead
            )
        )

        if not self.validate_schema(
            normalized
        ):
            raise ValueError(
                "Invalid normalized schema."
            )

        return normalized


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    enriched_lead = {

        "person_id": "123456",

        "first_name": "Alex",

        "last_name": "Doe",

        "email": "John@Acme.com",

        "job_title": "CTO",

        "company_name": "Acme Inc",

        "website":
            "https://acme.com",

        "industry":
            "Software",

        "employee_count": 250,

        "country": "USA"

    }

    normalizer = LeadNormalizer()

    normalized_lead = (
        normalizer.normalize(
            enriched_lead
        )
    )

    print(
        "Lead normalization complete."
    )

    print(
        normalized_lead
    )
