# email_generator.py

"""
email_generator.py

Reference implementation of the
Email Generation layer.

Responsible for:

- Prompt construction
- Initial email generation
- Follow-up generation
- Sequence creation

This module transforms research
context into personalized outreach
content.

Production implementation:
02-ai-outreach/workflows/ai-outreach-instantly.json
"""

from typing import Any


# =====================================================
# EMAIL GENERATOR
# =====================================================

class EmailGenerator:
    """
    Generates personalized outreach
    sequences using research context.
    """

    def __init__(
        self,
        llm_provider: str = "Groq"
    ):
        self.llm_provider = (
            llm_provider
        )

    # -------------------------------------------------
    # PROMPT CONSTRUCTION
    # -------------------------------------------------

    def build_prompt(
        self,
        context: dict[str, Any]
    ) -> str:
        """
        Construct prompt used
        for email generation.
        """

        lead = context.get(
            "lead",
            {}
        )

        research = context.get(
            "research",
            {}
        )

        return f"""
Prospect:
- Name: {lead.get('first_name')}
- Job Title: {lead.get('job_title')}
- Company: {lead.get('company_name')}

Research:
- Prospect Summary:
  {research.get('prospect_summary')}

- Company Summary:
  {research.get('company_summary')}

- Opportunity:
  {research.get('personalization_opportunity')}

Generate a personalized cold outreach
sequence.
"""

    # -------------------------------------------------
    # INITIAL EMAIL
    # -------------------------------------------------

    def generate_initial_email(
        self,
        context: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Generate first outreach email.
        """

        lead = context.get(
            "lead",
            {}
        )

        return {

            "subject":
                (
                    f"Quick idea for "
                    f"{lead.get('company_name')}"
                ),

            "body":
                (
                    f"Hi {lead.get('first_name')},\n\n"
                    f"I noticed your work at "
                    f"{lead.get('company_name')} "
                    f"and wanted to share a few "
                    f"ideas that may help improve "
                    f"efficiency and growth.\n\n"
                    f"Would you be open to a short "
                    f"conversation next week?"
                )

        }

    # -------------------------------------------------
    # FOLLOW-UP #1
    # -------------------------------------------------

    def generate_follow_up_1(
        self
    ) -> dict[str, Any]:
        """
        Generate first follow-up.
        """

        return {

            "body":
                (
                    "Just following up on my "
                    "previous message to see if "
                    "this would be relevant to "
                    "your current priorities."
                )

        }

    # -------------------------------------------------
    # FOLLOW-UP #2
    # -------------------------------------------------

    def generate_follow_up_2(
        self
    ) -> dict[str, Any]:
        """
        Generate second follow-up.
        """

        return {

            "body":
                (
                    "Wanted to share an additional "
                    "perspective that may be useful "
                    "for your team."
                )

        }

    # -------------------------------------------------
    # FOLLOW-UP #3
    # -------------------------------------------------

    def generate_follow_up_3(
        self
    ) -> dict[str, Any]:
        """
        Generate final follow-up.
        """

        return {

            "body":
                (
                    "Closing the loop here. "
                    "If improving efficiency or "
                    "growth is a priority this year, "
                    "I'd be happy to share ideas."
                )

        }

    # -------------------------------------------------
    # COMPLETE SEQUENCE
    # -------------------------------------------------

    def generate_sequence(
        self,
        context: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Generate complete outreach
        sequence.
        """

        prompt = self.build_prompt(
            context
        )

        return {

            "generation_provider":
                self.llm_provider,

            "prompt":
                prompt,

            "email_1":
                self.generate_initial_email(
                    context
                ),

            "follow_up_1":
                self.generate_follow_up_1(),

            "follow_up_2":
                self.generate_follow_up_2(),

            "follow_up_3":
                self.generate_follow_up_3()

        }


# =====================================================
# EXAMPLE USAGE
# =====================================================

if __name__ == "__main__":

    context = {

        "lead": {

            "first_name":
                "Alex",

            "job_title":
                "CTO",

            "company_name":
                "Acme Inc"

        },

        "research": {

            "prospect_summary":
                "Senior technology leader.",

            "company_summary":
                "Mid-sized SaaS company.",

            "personalization_opportunity":
                "Improve operational efficiency."

        }

    }

    generator = EmailGenerator()

    sequence = (
        generator.generate_sequence(
            context
        )
    )

    print(sequence)
