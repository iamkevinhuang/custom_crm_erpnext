app_title = "Custom CRM"

extend_doctype_class = {
    "Opportunity": [
        "custom_crm.overrides.opportunity.CustomOpportunity"
    ]
}
