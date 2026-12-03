from erpnext.crm.doctype.opportunity.opportunity import Opportunity

class CustomOpportunity(Opportunity):
    def has_active_quotation(self):
        # Jika user mengubah status ke "Quotation" atau "Converted" secara manual,
        # paksa sistem menganggap dokumen Quotation sudah ada (bypass validasi).
        if self.status in ["Quotation", "Converted"]:
            return True
        
        # Jika status selain itu (misal: Open, Lost, Closed),
        # jalankan validasi bawaan ERPNext seperti biasa.
        return super().has_active_quotation()