# timezone_resolver.py

"""
timezone_resolver.py

Reference implementation of the
Timezone Resolution layer.

Responsible for:

- Country normalization
- Timezone mapping
- Timezone validation
- AI fallback resolution

This module converts lead country
information into Instantly-compatible
timezone identifiers.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from typing import Any


# =====================================================
# TIMEZONE RESOLVER
# =====================================================

class TimezoneResolver:
    """
    Resolves campaign timezones
    from country information.
    """

    # -------------------------------------------------
    # COUNTRY NORMALIZATION
    # -------------------------------------------------

    COUNTRY_ALIASES = {

        "USA":
            "United States",

        "United States of America":
            "United States",

        "UK":
            "United Kingdom",

        "Great Britain":
            "United Kingdom"

    }

    # -------------------------------------------------
    # TIMEZONE MAPPING
    # -------------------------------------------------

    TIMEZONE_MAPPING = {

        "United States":
            "America/New_York",

        "Canada":
            "America/Toronto",

        "United Kingdom":
            "Europe/London",

        "Germany":
            "Europe/Berlin",

        "Australia":
            "Australia/Sydney",

        "India":
            "Asia/Kolkata"

    }

    # -------------------------------------------------

    def normalize_country(
        self,
        country: str
    ) -> str:
        """
        Standardize country names.
        """

        return (
            self.COUNTRY_ALIASES.get(
                country,
                country
            )
        )

    # -------------------------------------------------

    def resolve_from_mapping(
        self,
        country: str
    ) -> str | None:
        """
        Resolve timezone using
        predefined mappings.
        """

        return (
            self.TIMEZONE_MAPPING.get(
                country
            )
        )

    # -------------------------------------------------

    def validate_timezone(
        self,
        timezone: str
    ) -> bool:
        """
        Validate timezone format.
        """

        if not timezone:
            return False

        return "/" in timezone

    # -------------------------------------------------

    def ai_fallback(
        self,
        country: str
    ) -> str:
        """
        AI-assisted fallback resolution.

        Production workflow:
        Groq timezone resolution.
        """

        print(
            f"Using AI fallback "
            f"for: {country}"
        )

        fallback_timezones = {

            "Singapore":
                "Asia/Singapore",

            "New Zealand":
                "Pacific/Auckland",

            "South Africa":
                "Africa/Johannesburg"

        }

        return fallback_timezones.get(
            country,
            "UTC"
        )

    # -------------------------------------------------
    # MAIN RESOLUTION FLOW
    # -------------------------------------------------

    def resolve(
        self,
        country: str
    ) -> dict[str, Any]:
        """
        Execute complete timezone
        resolution workflow.
        """

        normalized_country = (
            self.normalize_country(
                country
            )
        )

        timezone = (
            self.resolve_from_mapping(
                normalized_country
            )
        )

        method = "mapping"

        if not timezone:

            timezone = (
                self.ai_fallback(
                    normalized_country
                )
            )

            method = "ai_fallback"

        if not self.validate_timezone(
            timezone
        ):
            raise ValueError(
                "Invalid timezone."
            )

        return {

            "country":
                normalized_country,

            "timezone":
                timezone,

            "resolution_method":
                method

        }


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    resolver = (
        TimezoneResolver()
    )

    result = resolver.resolve(
        "USA"
    )

    print(result)

    result = resolver.resolve(
        "Singapore"
    )

    print(result)
