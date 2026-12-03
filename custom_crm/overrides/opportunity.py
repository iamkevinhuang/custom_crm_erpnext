from erpnext.crm.doctype.opportunity.opportunity import Opportunity


class CustomOpportunity(Opportunity):
    def get_quotation_status(self):
        if self.status in ("Quotation", "Converted"):
            return self.status
        return super().get_quotation_status()
