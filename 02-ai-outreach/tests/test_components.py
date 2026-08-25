import sys
from pathlib import Path

# Both subsystems use a local package named `src`. Clear any previously
# imported subsystem package before loading this subsystem's implementation.
for module_name in list(sys.modules):
    if module_name == "src" or module_name.startswith("src."):
        del sys.modules[module_name]

sys.path.insert(0, str(Path(__file__).parents[1]))

from src.campaigns.campaign_manager import CampaignManager
from src.generation.email_generator import EmailGenerator
from src.payloads.payload_builder import PayloadBuilder
from src.research.prospect_research import ProspectResearch
from src.timezone.timezone_resolver import TimezoneResolver


def test_timezone_resolution():
    result = TimezoneResolver().resolve('USA')
    assert result['timezone'] == 'America/New_York'


def test_campaign_reuse():
    manager = CampaignManager([{'campaign_id': 'cmp_us', 'campaign_name': 'US', 'country': 'United States', 'timezone': 'America/New_York'}])
    result = manager.assign_campaign({'country': 'United States'}, 'America/New_York')
    assert result['campaign_id'] == 'cmp_us'


def test_email_sequence_contains_followups():
    context = {'lead': {'first_name': 'John', 'job_title': 'CTO', 'company_name': 'Acme'}, 'research': {}}
    sequence = EmailGenerator().generate_sequence(context)
    assert sequence['email_1']['subject']
    assert sequence['follow_up_1']['body']


def test_payload_builder_returns_valid_payload():
    lead = {'email': 'john@example.com', 'person_id': '1', 'first_name': 'John', 'last_name': 'Doe'}
    campaign = {'campaign_id': 'cmp_us', 'campaign_name': 'US', 'country': 'United States', 'timezone': 'America/New_York'}
    context = {'lead': lead, 'research': {}}
    sequence = EmailGenerator().generate_sequence(context)
    payload = PayloadBuilder().build(lead, campaign, context, sequence)
    assert PayloadBuilder().validate_payload(payload)
