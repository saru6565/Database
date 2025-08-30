import pandas as pd
import os
import django

# Settingup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pbdb.settings')
django.setup()

from pbapp.models import PesticideEntry, NoEvidencePesticide

# Importing data for PesticideEntry
df1 = pd.read_excel('pesticide_data.xlsx')  # or use read_csv() for CSV

for _, row in df1.iterrows():
    PesticideEntry.objects.create(
        pesticide=row.get('pesticide'),
        microorganism=row.get('microorganism'),
        phylum=row.get('phylum'),
        family=row.get('family'),
        strain=row.get('strain'),
        rrna_16s=row.get('rrna_16s'),
        tax_id=row.get('tax_id'),
        reference=row.get('reference'),
        category=row.get('category'),
        publication_year=row.get('publication_year'),
        substrate=row.get('substrate'),
        manufacturer=row.get('manufacturer'),
        evidence_by_microbe=row.get('evidence_by_microbe'),
        microbe_equipment=row.get('microbe_equipment'),
        isolation_environment=row.get('isolation_environment'),
        degradation_time_days=row.get('degradation_time_days'),
        isolation_location=row.get('isolation_location'),
        enzyme=row.get('enzyme'),
        evidence_of_enzyme=row.get('evidence_of_enzyme'),
        enzyme_equipment=row.get('enzyme_equipment'),
        gene=row.get('gene'),
        genbank_id=row.get('genbank_id'),
        enzyme_sequence=row.get('enzyme_sequence'),
    )

print("✅ PesticideEntry data imported.")

# Importing data for NoEvidencePesticide
df2 = pd.read_excel('no_evidence_pesticides.xlsx')

for _, row in df2.iterrows():
    NoEvidencePesticide.objects.create(
        pesticide=row.get('pesticide'),
        evidence_of_biodegradation=row.get('evidence_of_biodegradation')
    )

print("✅ NoEvidencePesticide data imported.")

