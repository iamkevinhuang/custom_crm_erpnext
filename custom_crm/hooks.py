app_name = "custom_crm"
app_title = "Custom CRM"
app_publisher = "PT Trigatech Otomasi Indonesia"
app_description = "Custom CRM extensions for ERPNext"
app_email = "dev@trigatech.com"
app_license = "MIT"

extend_doctype_class = {
    "Opportunity": [
        "custom_crm.overrides.opportunity.CustomOpportunity"
    ]
}
