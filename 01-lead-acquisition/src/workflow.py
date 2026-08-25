"""High-level lead acquisition pipeline.

This module is an executable reference implementation of the workflow
orchestration. External systems such as the lead source, CRM and storage are
represented by injected callables so the core pipeline stays vendor-agnostic.
"""
from collections.abc import Callable
from typing import Any

from .apollo_collector import ApolloCollector, ICPConfiguration
from .lead_enrichment import LeadEnrichment
from .lead_normalizer import LeadNormalizer
from .lead_deduplicator import LeadDeduplicator


class LeadAcquisitionWorkflow:
    """Discover, enrich, normalize, deduplicate and store leads."""

    def __init__(
        self,
        collector: ApolloCollector,
        enrichment: LeadEnrichment,
        normalizer: LeadNormalizer,
        deduplicator: LeadDeduplicator,
        raw_store: Callable[[list[dict[str, Any]]], None] | None = None,
        refined_store: Callable[[list[dict[str, Any]]], None] | None = None,
    ) -> None:
        self.collector = collector
        self.enrichment = enrichment
        self.normalizer = normalizer
        self.deduplicator = deduplicator
        self.raw_store = raw_store or (lambda leads: None)
        self.refined_store = refined_store or (lambda leads: None)

    def discover_prospects(self, icp: ICPConfiguration) -> list[dict[str, Any]]:
        return self.collector.discover(icp)

    def enrich_prospects(self, prospects: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [self.enrichment.enrich(prospect) for prospect in prospects]

    def normalize_leads(self, leads: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [self.normalizer.normalize(lead) for lead in leads]

    def remove_duplicates(self, leads: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return self.deduplicator.remove_duplicates(leads)

    def execute(self, icp: ICPConfiguration) -> list[dict[str, Any]]:
        prospects = self.discover_prospects(icp)
        enriched = self.enrich_prospects(prospects)
        normalized = self.normalize_leads(enriched)
        unique = self.remove_duplicates(normalized)
        self.raw_store(enriched)
        self.refined_store(unique)
        return unique
