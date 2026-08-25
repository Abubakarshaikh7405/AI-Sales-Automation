# payload_builder.py

"""
payload_builder.py

Reference implementation of the
Payload Preparation layer.

Responsible for:

- Payload assembly
- Payload validation
- Deployment preparation

This module combines campaign,
lead, research, and email data
into a deployment-ready payload.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from typing import Any


# =====================================================
# PAYLOAD BUILDER
# =====================================================

class PayloadBuilder:
    """
    Builds deployment-ready payloads
    for Instantly.
    """

    # -------------------------------------------------
    # CAMPAIGN SECTION
    # -------------------------------------------------

    def build_campaign_section(
        self,
        campaign: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Build campaign payload section.
        """

        return {

            "campaign_id":
                campaign.get(
                    "campaign_id"
                ),

            "campaign_name":
                campaign.get(
                    "campaign_name"
                ),

            "timezone":
                campaign.get(
                    "timezone"
                )

        }

    # -------------------------------------------------
    # LEAD SECTION
    # -------------------------------------------------

    def build_lead_section(
        self,
        lead: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Build lead payload section.
        """

        return {

            "email":
                lead.get("email"),

            "first_name":
                lead.get(
                    "first_name"
                ),

            "last_name":
                lead.get(
                    "last_name"
                ),

            "job_title":
                lead.get(
                    "job_title"
                ),

            "company_name":
                lead.get(
                    "company_name"
                ),

            "country":
                lead.get(
                    "country"
                )

        }

    # -------------------------------------------------
    # RESEARCH SECTION
    # -------------------------------------------------

    def build_research_section(
        self,
        context: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Build research payload section.
        """

        return context.get(
            "research",
            {}
        )

    # -------------------------------------------------
    # EMAIL SECTION
    # -------------------------------------------------

    def build_email_section(
        self,
        sequence: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Build email sequence section.
        """

        return {

            "email_1":
                sequence.get(
                    "email_1"
                ),

            "follow_up_1":
                sequence.get(
                    "follow_up_1"
                ),

            "follow_up_2":
                sequence.get(
                    "follow_up_2"
                ),

            "follow_up_3":
                sequence.get(
                    "follow_up_3"
                )

        }

    # -------------------------------------------------
    # VALIDATION
    # -------------------------------------------------

    def validate_payload(
        self,
        payload: dict[str, Any]
    ) -> bool:
        """
        Validate deployment payload.
        """

        campaign = payload.get(
            "campaign",
            {}
        )

        lead = payload.get(
            "lead",
            {}
        )

        required_fields = [

            campaign.get(
                "campaign_id"
            ),

            lead.get(
                "email"
            )

        ]

        return all(
            required_fields
        )

    # -------------------------------------------------
    # MAIN PAYLOAD BUILDER
    # -------------------------------------------------

    def build(
        self,
        lead: dict[str, Any],
        campaign: dict[str, Any],
        context: dict[str, Any],
        sequence: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Build complete deployment
        payload.
        """

        payload = {

            "campaign":
                self.build_campaign_section(
                    campaign
                ),

            "lead":
                self.build_lead_section(
                    lead
                ),

            "research":
                self.build_research_section(
                    context
                ),

            "email_sequence":
                self.build_email_section(
                    sequence
                )

        }

        if not self.validate_payload(
            payload
        ):
            raise ValueError(
                "Invalid deployment payload."
            )

        return payload


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    campaign = {

        "campaign_id":
            "cmp_us",

        "campaign_name":
            "United States - SaaS",

        "timezone":
            "America/New_York"
    }

    lead = {

        "email":
            "alex@example.com",

        "first_name":
            "Alex",

        "last_name":
            "Doe",

        "company_name":
            "Acme Inc",

        "country":
            "United States"
    }

    context = {

        "research": {

            "prospect_summary":
                "Technology leader.",

            "company_summary":
                "Growing SaaS company."

        }

    }

    sequence = {

        "email_1": {},

        "follow_up_1": {},

        "follow_up_2": {},

        "follow_up_3": {}

    }

    builder = PayloadBuilder()

    payload = builder.build(

        lead,
        campaign,
        context,
        sequence

    )

    print(payload)
