# apollo_collector.py

"""
apollo_collector.py

Reference implementation of the
Lead Discovery layer.

Responsible for:

- Loading ICP criteria
- Building Apollo search filters
- Searching Apollo
- Validating discovered prospects

This module represents the
Prospect Discovery phase of the
Lead Acquisition System.

Production implementation:
workflow/apollo-lead-acquisition.json
"""

from dataclasses import dataclass
from typing import Any


# =====================================================
# ICP CONFIGURATION MODEL
# =====================================================

@dataclass
class ICPConfiguration:
    """
    Defines the targeting criteria
    used for prospect discovery.
    """

    job_titles: list[str]
    industries: list[str]
    countries: list[str]

    employee_range: str
    revenue_range: str


# =====================================================
# APOLLO COLLECTOR
# =====================================================

class ApolloCollector:
    """
    Discovers prospects using
    Apollo search endpoints.
    """

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key

    # -------------------------------------------------
    # ICP CONFIGURATION
    # -------------------------------------------------

    def build_search_parameters(
        self,
        icp: ICPConfiguration
    ) -> dict[str, Any]:
        """
        Convert business requirements
        into Apollo-compatible filters.
        """

        return {
            "job_titles": icp.job_titles,
            "industries": icp.industries,
            "countries": icp.countries,
            "employee_range": icp.employee_range,
            "revenue_range": icp.revenue_range
        }

    # -------------------------------------------------
    # APOLLO SEARCH
    # -------------------------------------------------

    def search_prospects(
        self,
        search_parameters: dict[str, Any]
    ) -> list[dict[str, Any]]:
        """
        Execute prospect search.

        Production workflow:
        Apollo Search API
        """

        print(
            "Searching Apollo..."
        )

        # Example response

        return [
            {
                "person_id": "123456",
                "first_name": "Alex",
                "last_name": "Doe",
                "job_title": "CTO",
                "company_name": "Acme Inc",
                "linkedin_url":
                    "linkedin.com/in/johndoe"
            }
        ]

    # -------------------------------------------------
    # DISCOVERY VALIDATION
    # -------------------------------------------------

    def validate_prospect(
        self,
        prospect: dict[str, Any]
    ) -> bool:
        """
        Ensure prospect contains
        minimum required information.
        """

        required_fields = [

            "person_id",
            "first_name",
            "last_name",
            "company_name"

        ]

        return all(
            prospect.get(field)
            for field in required_fields
        )

    # -------------------------------------------------

    def validate_results(
        self,
        prospects: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """
        Filter invalid records.
        """

        valid_prospects = []

        for prospect in prospects:

            if self.validate_prospect(
                prospect
            ):
                valid_prospects.append(
                    prospect
                )

        return valid_prospects

    # -------------------------------------------------
    # MAIN DISCOVERY FLOW
    # -------------------------------------------------

    def discover(
        self,
        icp: ICPConfiguration
    ) -> list[dict[str, Any]]:
        """
        Execute complete discovery flow.
        """

        search_parameters = (
            self.build_search_parameters(
                icp
            )
        )

        prospects = (
            self.search_prospects(
                search_parameters
            )
        )

        validated = (
            self.validate_results(
                prospects
            )
        )

        return validated


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    icp = ICPConfiguration(

        job_titles=[
            "CTO",
            "Founder"
        ],

        industries=[
            "Software",
            "SaaS"
        ],

        countries=[
            "United States"
        ],

        employee_range="50-500",

        revenue_range="1M-50M"

    )

    collector = ApolloCollector(
        api_key=None
    )

    prospects = (
        collector.discover(icp)
    )

    print(
        f"Discovered "
        f"{len(prospects)} prospects"
    )
