"""High-level AI outreach pipeline.

The workflow is deliberately vendor-agnostic at the orchestration layer.
Concrete lead-source, LLM, CRM and outreach integrations can be injected.
"""
from typing import Any

from .campaigns.campaign_manager import CampaignManager
from .deduplication.lead_deduplicator import LeadDeduplicator
from .generation.email_generator import EmailGenerator
from .integrations.outreach_client import InstantlyClient
from .logging.processing_logger import ProcessingLogger
from .payloads.payload_builder import PayloadBuilder
from .research.prospect_research import ProspectResearch
from .timezone.timezone_resolver import TimezoneResolver


class AIOutreachWorkflow:
    """Prepare and deploy a personalized outreach sequence."""

    def __init__(
        self,
        campaign_manager: CampaignManager,
        timezone_resolver: TimezoneResolver,
        deduplicator: LeadDeduplicator,
        researcher: ProspectResearch,
        email_generator: EmailGenerator,
        payload_builder: PayloadBuilder,
        outreach_client: InstantlyClient,
        logger: ProcessingLogger,
    ) -> None:
        self.campaign_manager = campaign_manager
        self.timezone_resolver = timezone_resolver
        self.deduplicator = deduplicator
        self.researcher = researcher
        self.email_generator = email_generator
        self.payload_builder = payload_builder
        self.outreach_client = outreach_client
        self.logger = logger

    def execute(self, lead: dict[str, Any]) -> dict[str, Any]:
        if not self.deduplicator.validate_input(lead, lead.get('campaign_id', 'default')):
            self.logger.log_validation_failure('Invalid outreach lead input')
            return {'status': 'validation_failed', 'lead': lead}

        timezone = self.timezone_resolver.resolve(lead.get('country', ''))
        campaign = self.campaign_manager.assign_campaign(lead, timezone['timezone'])
        if not self.campaign_manager.validate_campaign(campaign):
            self.logger.log_validation_failure('Invalid campaign configuration')
            return {'status': 'validation_failed', 'lead': lead}

        duplicate = self.deduplicator.check(lead, campaign['campaign_id'])
        if duplicate.get('is_duplicate'):
            self.logger.log_duplicate(lead.get('email', ''), campaign['campaign_id'])
            return {'status': 'duplicate', 'lead': lead, 'campaign': campaign}

        context = self.researcher.build_context_package(lead)
        sequence = self.email_generator.generate_sequence(context)
        payload = self.payload_builder.build(lead, campaign, context, sequence)
        result = self.outreach_client.execute(payload)

        if result.get('status') in {'deployed', 'success'}:
            self.logger.log_success(lead.get('email', ''), campaign['campaign_id'], str(lead.get('person_id', lead.get('id', ''))))
        else:
            self.logger.log_deployment_failure(campaign['campaign_id'], str(result.get('error', 'deployment failed')))

        return {'status': result.get('status', 'unknown'), 'campaign': campaign, 'payload': payload, 'result': result}
