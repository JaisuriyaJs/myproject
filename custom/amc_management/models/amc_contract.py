from odoo import api, fields, models, _

class AmcContract(models.Model):
    _name = "amc.contract"
    _description = "AMC Contract"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "create_date desc"

    name = fields.Char("Contract Number", required=True, copy=False, default=lambda s: _("New"))
    partner_id = fields.Many2one("res.partner", string="Customer", required=True, tracking=True)
    order_id = fields.Many2one("sale.order", string="AMC Quotation", tracking=True)

    project_name = fields.Char("Project Name")
    lift_no = fields.Char("Lift/Equipment No.")
    units = fields.Integer("No. of Units", default=1)
    service_type = fields.Selection([
        ("comp", "Comprehensive"),
        ("noncomp", "Non-Comprehensive"),
    ], string="Type of Service", default="comp")
    billing_plan = fields.Selection([
        ("half_yearly_advance", "Half yearly in Advance"),
        ("quarterly_advance", "Quarterly in Advance"),
        ("yearly_advance", "Yearly in Advance"),
        ("custom", "Custom"),
    ], string="Billing Plan", default="half_yearly_advance")
    frequency = fields.Selection([
        ("monthly", "Monthly"),
        ("quarterly", "Quarterly"),
        ("half_yearly", "Half Yearly"),
        ("yearly", "Yearly"),
    ], string="Frequency of Service", default="monthly")

    contract_line_ids = fields.One2many("amc.contract.line", "contract_id", string="Contract Periods")
    total_amount = fields.Monetary("Total (Excl. VAT)", compute="_compute_totals", store=True, currency_field="currency_id")
    total_vat = fields.Monetary("VAT Total", compute="_compute_totals", store=True, currency_field="currency_id")
    grand_total = fields.Monetary("Grand Total", compute="_compute_totals", store=True, currency_field="currency_id")

    currency_id = fields.Many2one("res.currency", default=lambda self: self.env.company.currency_id.id)

    state = fields.Selection([
        ("draft", "Draft"),
        ("active", "Active"),
        ("expired", "Expired"),
        ("cancelled", "Cancelled"),
    ], default="draft", tracking=True)

    @api.depends("contract_line_ids.amount", "contract_line_ids.vat_amount", "contract_line_ids.total_amount")
    def _compute_totals(self):
        for rec in self:
            rec.total_amount = sum(rec.contract_line_ids.mapped("amount"))
            rec.total_vat = sum(rec.contract_line_ids.mapped("vat_amount"))
            rec.grand_total = sum(rec.contract_line_ids.mapped("total_amount"))

    def action_set_active(self):
        self.write({"state": "active"})

    def action_set_expired(self):
        self.write({"state": "expired"})

    def action_set_cancelled(self):
        self.write({"state": "cancelled"})


class AmcContractLine(models.Model):
    _name = "amc.contract.line"
    _description = "AMC Contract Period Line"
    _order = "date_from asc"

    contract_id = fields.Many2one("amc.contract", string="Contract", required=True, ondelete="cascade")
    date_from = fields.Date("From", required=True)
    date_to = fields.Date("To", required=True)

    amount = fields.Monetary("Contract Value (Excl. VAT)", required=True, default=0.0,
                             currency_field="currency_id")
    vat_percent = fields.Float("VAT %", default=5.0)
    vat_amount = fields.Monetary("VAT Amount", compute="_compute_totals", store=True,
                                 currency_field="currency_id")
    total_amount = fields.Monetary("Total Amount (Incl. VAT)", compute="_compute_totals", store=True,
                                   currency_field="currency_id")
    currency_id = fields.Many2one(related="contract_id.currency_id", store=True, readonly=True)

    @api.depends("amount", "vat_percent")
    def _compute_totals(self):
        for line in self:
            vat = (line.amount or 0.0) * (line.vat_percent or 0.0) / 100.0
            line.vat_amount = vat
            line.total_amount = (line.amount or 0.0) + vat
