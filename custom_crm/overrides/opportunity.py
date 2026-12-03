from erpnext.crm.doctype.opportunity.opportunity import Opportunity

class CustomOpportunity(Opportunity):
    def has_active_quotation(self):
        if self.status in ["Quotation", "Converted"]:
            return True
        return super().has_active_quotation()