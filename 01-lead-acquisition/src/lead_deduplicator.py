"""Duplicate prevention for the lead acquisition pipeline."""
from typing import Any


class LeadDeduplicator:
    """Detect and remove duplicates using stable lead identifiers."""

    def __init__(self, existing_leads: list[dict[str, Any]]) -> None:
        self.existing_leads = existing_leads

    @staticmethod
    def _normalize_email(email: str | None) -> str:
        return (email or "").strip().lower()

    def person_id_exists(self, person_id: str | None) -> bool:
        if not person_id:
            return False
        return any(lead.get("person_id") == person_id for lead in self.existing_leads)

    def email_exists(self, email: str | None) -> bool:
        normalized = self._normalize_email(email)
        if not normalized:
            return False
        return any(self._normalize_email(lead.get("email")) == normalized for lead in self.existing_leads)

    def is_duplicate(self, lead: dict[str, Any]) -> bool:
        return self.person_id_exists(lead.get("person_id")) or self.email_exists(lead.get("email"))

    def remove_duplicates(self, leads: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Remove duplicates against the repository and within the current batch."""
        unique: list[dict[str, Any]] = []
        seen_person_ids: set[str] = set()
        seen_emails: set[str] = set()

        for lead in leads:
            person_id = str(lead.get("person_id") or "").strip()
            email = self._normalize_email(lead.get("email"))

            if self.is_duplicate(lead):
                continue
            if person_id and person_id in seen_person_ids:
                continue
            if email and email in seen_emails:
                continue

            unique.append(lead)
            if person_id:
                seen_person_ids.add(person_id)
            if email:
                seen_emails.add(email)

        return unique

    def log_duplicate(self, lead: dict[str, Any]) -> dict[str, Any]:
        return {
            "record_type": "duplicate",
            "person_id": lead.get("person_id"),
            "email": lead.get("email"),
            "status": "discarded",
        }


if __name__ == "__main__":
    repository = [{"person_id": "123456", "email": "alex@example.com"}]
    incoming = [
        {"person_id": "123456", "email": "alex@example.com"},
        {"person_id": "789101", "email": "jane@company.com"},
        {"person_id": "789101", "email": "jane@company.com"},
    ]
    result = LeadDeduplicator(repository).remove_duplicates(incoming)
    print(f"Unique leads: {len(result)}")
