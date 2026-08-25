# campaign_manager.py

"""
campaign_manager.py

Reference implementation of the
Campaign Management layer.

Responsible for:

- Campaign lookup
- Campaign reuse
- Campaign creation
- Campaign assignment

This module determines where a lead
should be deployed within Instantly.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from typing import Any


# =====================================================
# CAMPAIGN MANAGER
# =====================================================

class CampaignManager:
    """
    Handles campaign discovery,
    creation, and assignment.
    """

    def __init__(
        self,
        existing_campaigns: list[dict[str, Any]]
    ):
        self.existing_campaigns = (
            existing_campaigns
        )

    # -------------------------------------------------
    # CAMPAIGN LOOKUP
    # -------------------------------------------------

    def find_campaign(
        self,
        country: str
    ) -> dict[str, Any] | None:
        """
        Search for an existing campaign
        matching the lead country.
        """

        for campaign in self.existing_campaigns:

            if (
                campaign.get("country")
                == country
            ):
                return campaign

        return None

    # -------------------------------------------------
    # CAMPAIGN CREATION
    # -------------------------------------------------

    def create_campaign(
        self,
        country: str,
        timezone: str
    ) -> dict[str, Any]:
        """
        Create a new campaign when
        no reusable campaign exists.
        """

        campaign = {

            "campaign_id":
                f"cmp_{country.lower()}",

            "campaign_name":
                f"{country} - SaaS",

            "country":
                country,

            "timezone":
                timezone,

            "status":
                "created"

        }

        return campaign

    # -------------------------------------------------
    # CAMPAIGN ASSIGNMENT
    # -------------------------------------------------

    def assign_campaign(
        self,
        lead: dict[str, Any],
        timezone: str
    ) -> dict[str, Any]:
        """
        Assign campaign to lead.
        """

        country = lead.get(
            "country"
        )

        existing_campaign = (
            self.find_campaign(
                country
            )
        )

        if existing_campaign:

            return {

                **existing_campaign,

                "status":
                    "reused"

            }

        return self.create_campaign(
            country,
            timezone
        )

    # -------------------------------------------------
    # VALIDATION
    # -------------------------------------------------

    def validate_campaign(
        self,
        campaign: dict[str, Any]
    ) -> bool:
        """
        Validate campaign structure.
        """

        required_fields = [

            "campaign_id",

            "campaign_name",

            "country",

            "timezone"

        ]

        return all(

            campaign.get(field)

            for field
            in required_fields

        )


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    campaigns = [

        {
            "campaign_id":
                "campaign_example_us",

            "campaign_name":
                "United States - SaaS",

            "country":
                "United States",

            "timezone":
                "America/New_York"
        }

    ]

    lead = {

        "email":
            "alex@example.com",

        "country":
            "United States"
    }

    manager = CampaignManager(
        campaigns
    )

    campaign = (
        manager.assign_campaign(
            lead,
            "America/New_York"
        )
    )

    print(
        campaign
    )
