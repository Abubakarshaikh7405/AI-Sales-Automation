# outreach_client.py

"""
instantly_client.py

Reference implementation of the
Instantly Integration layer.

Responsible for:

- Request preparation
- Lead deployment
- Campaign assignment
- Response validation
- Deployment tracking

This module communicates with
Instantly and deploys prospects
into outreach campaigns.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from typing import Any


# =====================================================
# INSTANTLY CLIENT
# =====================================================

class InstantlyClient:
    """
    Handles lead deployment
    to Instantly.
    """

    def __init__(
        self,
        api_key: str | None = None
    ):
        self.api_key = api_key

    # -------------------------------------------------
    # REQUEST PREPARATION
    # -------------------------------------------------

    def build_request(
        self,
        payload: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Build Instantly-compatible
        request payload.
        """

        return {

            "campaign_id":
                payload["campaign"][
                    "campaign_id"
                ],

            "lead":
                payload["lead"],

            "email_sequence":
                payload[
                    "email_sequence"
                ]

        }

    # -------------------------------------------------
    # VALIDATION
    # -------------------------------------------------

    def validate_request(
        self,
        request: dict[str, Any]
    ) -> bool:
        """
        Validate deployment request.
        """

        return all([

            request.get(
                "campaign_id"
            ),

            request.get(
                "lead"
            )

        ])

    # -------------------------------------------------
    # DEPLOYMENT
    # -------------------------------------------------

    def deploy(
        self,
        request: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Deploy lead to Instantly.

        Production workflow:
        Instantly API request.
        """

        print(
            "Deploying lead to Instantly..."
        )

        return {

            "status":
                "success",

            "campaign_id":
                request.get(
                    "campaign_id"
                ),

            "lead_id":
                "lead_123456",

            "message":
                (
                    "Lead successfully "
                    "deployed."
                )

        }

    # -------------------------------------------------
    # RESPONSE VALIDATION
    # -------------------------------------------------

    def validate_response(
        self,
        response: dict[str, Any]
    ) -> bool:
        """
        Validate deployment response.
        """

        return (

            response.get("status")
            == "success"

            and

            response.get("lead_id")
            is not None

        )

    # -------------------------------------------------
    # MAIN DEPLOYMENT FLOW
    # -------------------------------------------------

    def execute(
        self,
        payload: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Execute complete deployment flow.
        """

        request = (
            self.build_request(
                payload
            )
        )

        if not self.validate_request(
            request
        ):
            raise ValueError(
                "Invalid deployment request."
            )

        response = (
            self.deploy(
                request
            )
        )

        if not self.validate_response(
            response
        ):
            raise ValueError(
                "Deployment failed."
            )

        return response


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    payload = {

        "campaign": {

            "campaign_id":
                "campaign_example_us"

        },

        "lead": {

            "email":
                "alex@example.com",

            "first_name":
                "Alex"
        },

        "email_sequence": {

            "email_1": {},

            "follow_up_1": {},

            "follow_up_2": {},

            "follow_up_3": {}

        }

    }

    client = InstantlyClient(
        api_key="YOUR_API_KEY"
    )

    result = client.execute(
        payload
    )

    print(result)
