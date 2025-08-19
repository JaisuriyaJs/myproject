from odoo import api, fields, models, _
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_amc_quotation = fields.Boolean(
        string="AMC Quotation",
        help="If checked, this Sale Order represents an AMC quotation."
    )
    amc_project_name = fields.Char("Project Name")
    amc_lift_no = fields.Char("Lift/Equipment No.")
    amc_units = fields.Integer("No. of Units", default=1)
    amc_service_type = fields.Selection([
        ("comp", "Comprehensive"),
        ("noncomp", "Non-Comprehensive"),
    ], string="Type of Service", default="comp")
    amc_billing_plan = fields.Selection([
        ("half_yearly_advance", "Half yearly in Advance"),
        ("quarterly_advance", "Quarterly in Advance"),
        ("yearly_advance", "Yearly in Advance"),
        ("custom", "Custom"),
    ], string="Billing Plan", default="half_yearly_advance")
    amc_frequency = fields.Selection([
        ("monthly", "Monthly"),
        ("quarterly", "Quarterly"),
        ("half_yearly", "Half Yearly"),
        ("yearly", "Yearly"),
    ], string="Frequency of Service", default="monthly")

    amc_period_ids = fields.One2many(
        "amc.quotation.line", "order_id", string="AMC Periods",
        help="Periods (e.g., year-wise) with amount, VAT, total to appear on the AMC quotation."
    )

    amc_total_amount = fields.Monetary(
        string="AMC Total", compute="_compute_amc_totals", store=True, currency_field="currency_id"
    )
    amc_total_vat = fields.Monetary(
        string="AMC VAT Total", compute="_compute_amc_totals", store=True, currency_field="currency_id"
    )
    amc_grand_total = fields.Monetary(
        string="AMC Grand Total", compute="_compute_amc_totals", store=True, currency_field="currency_id"
    )

    amc_contract_count = fields.Integer(compute="_compute_amc_contract_count", string="Contracts")

    @api.depends("amc_period_ids.amount", "amc_period_ids.vat_amount", "amc_period_ids.total_amount")
    def _compute_amc_totals(self):
        for order in self:
            order.amc_total_amount = sum(order.amc_period_ids.mapped("amount"))
            order.amc_total_vat = sum(order.amc_period_ids.mapped("vat_amount"))
            order.amc_grand_total = sum(order.amc_period_ids.mapped("total_amount"))

    def _compute_amc_contract_count(self):
        for order in self:
            order.amc_contract_count = self.env["amc.contract"].search_count([("order_id", "=", order.id)])

    def action_view_amc_contracts(self):
        self.ensure_one()
        action = self.env.ref("amc_management.action_amc_contract").read()[0]
        action["domain"] = [("order_id", "=", self.id)]
        action["context"] = {"default_order_id": self.id, "default_partner_id": self.partner_id.id}
        return action

    def action_create_amc_contract(self):
        for order in self:
            if not order.is_amc_quotation:
                raise UserError(_("Enable 'AMC Quotation' on this order before creating a contract."))
            if not order.partner_id:
                raise UserError(_("Please set a Customer on the order."))
            if not order.amc_period_ids:
                raise UserError(_("Please add at least one AMC period line."))

            contract_vals = {
                "name": self.env["ir.sequence"].next_by_code("amc.contract") or _("New"),
                "partner_id": order.partner_id.id,
                "order_id": order.id,
                "project_name": order.amc_project_name,
                "lift_no": order.amc_lift_no,
                "units": order.amc_units,
                "service_type": order.amc_service_type,
                "billing_plan": order.amc_billing_plan,
                "frequency": order.amc_frequency,
                "state": "active",
                "contract_line_ids": [(0, 0, {
                    "date_from": l.date_from,
                    "date_to": l.date_to,
                    "amount": l.amount,
                    "vat_percent": l.vat_percent,
                    "vat_amount": l.vat_amount,
                    "total_amount": l.total_amount,
                }) for l in order.amc_period_ids],
            }
            self.env["amc.contract"].create(contract_vals)
        return self.action_view_amc_contracts()


class AmcQuotationLine(models.Model):
    _name = "amc.quotation.line"
    _description = "AMC Quotation Period Line"
    _order = "date_from asc"

    order_id = fields.Many2one("sale.order", string="Order", required=True, ondelete="cascade")
    date_from = fields.Date("From", required=True)
    date_to = fields.Date("To", required=True)

    amount = fields.Monetary("Contract Value (Excl. VAT)", required=True, default=0.0,
                             currency_field="currency_id")
    vat_percent = fields.Float("VAT %", default=5.0)
    vat_amount = fields.Monetary("VAT Amount", compute="_compute_totals", store=True,
                                 currency_field="currency_id")
    total_amount = fields.Monetary("Total Amount (Incl. VAT)", compute="_compute_totals", store=True,
                                   currency_field="currency_id")
    currency_id = fields.Many2one(related="order_id.currency_id", store=True, readonly=True)

    @api.depends("amount", "vat_percent")
    def _compute_totals(self):
        for rec in self:
            vat = (rec.amount or 0.0) * (rec.vat_percent or 0.0) / 100.0
            rec.vat_amount = vat
            rec.total_amount = (rec.amount or 0.0) + vat
