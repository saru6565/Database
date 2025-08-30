# registering my model here

from django.contrib import admin
from .models import PesticideEntry, NoEvidencePesticide

@admin.register(PesticideEntry)
class PesticideEntryAdmin(admin.ModelAdmin):
    list_display = ('pesticide', 'microorganism', 'enzyme', 'gene', 'degradation_time_days')
    search_fields = ('pesticide', 'microorganism', 'enzyme', 'gene')
    list_filter = ('publication_year', 'category', 'isolation_environment')

@admin.register(NoEvidencePesticide)
class NoEvidencePesticideAdmin(admin.ModelAdmin):
    list_display = ('pesticide', 'evidence_of_biodegradation')
    search_fields = ('pesticide',)

