{
    "name": "AMC Management (Quotation & Contracts)",
    "summary": "AMC Quotation on Sale Order + Custom AMC Contracts for Odoo Community",
    "version": "18.0.1.0.0",
    "author": "Zlatan + Lucy",
    "license": "LGPL-3",
    "website": "https://example.com",
    "depends": ["base", "sale"],
    "data": [
        "security/ir.model.access.csv",
        "data/sequence.xml",
        "views/sale_order_views.xml",
        "views/amc_contract_views.xml",
        "reports/report_actions.xml",
        "reports/report_amc_quotation.xml",
        "reports/report_amc_contract.xml"
    ],
    "assets": {},
    "installable": True,
    "application": True
}
