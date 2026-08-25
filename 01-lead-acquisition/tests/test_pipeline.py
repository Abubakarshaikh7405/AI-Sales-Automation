import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from src.apollo_collector import ApolloCollector, ICPConfiguration
from src.lead_deduplicator import LeadDeduplicator
from src.lead_enrichment import LeadEnrichment
from src.lead_normalizer import LeadNormalizer
from src.workflow import LeadAcquisitionWorkflow


def test_normalizer_creates_canonical_schema():
    lead = {
        'person_id': '1', 'first_name': 'John', 'last_name': 'Doe',
        'company_name': 'Acme', 'email': ' JOHN@ACME.COM ', 'country': 'USA'
    }
    normalized = LeadNormalizer().normalize(lead)
    assert normalized['email'] == 'john@acme.com'
    assert normalized['country'] == 'United States'
    assert normalized['full_name'] == 'John Doe'


def test_deduplicator_removes_existing_and_duplicate_records():
    existing = [{'person_id': '1', 'email': 'existing@example.com'}]
    dedup = LeadDeduplicator(existing)
    leads = [
        {'person_id': '1', 'email': 'existing@example.com'},
        {'person_id': '2', 'email': 'new@example.com'},
        {'person_id': '2', 'email': 'new@example.com'},
    ]
    unique = dedup.remove_duplicates(leads)
    assert len(unique) == 1
    assert unique[0]['person_id'] == '2'


def test_reference_workflow_executes_without_external_network_calls():
    collector = ApolloCollector()
    enrichment = LeadEnrichment()
    workflow = LeadAcquisitionWorkflow(
        collector, enrichment, LeadNormalizer(), LeadDeduplicator([])
    )
    icp = ICPConfiguration(['CTO'], ['SaaS'], ['United States'], '50-500', '1M-50M')
    result = workflow.execute(icp)
    assert result
    assert result[0]['enrichment_status'] == 'completed'
