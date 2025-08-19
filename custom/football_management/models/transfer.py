from odoo import api, fields, models

TRANSFER_STATE = [
    ("draft", "Draft"),
    ("offer", "Offer Made"),
    ("negotiation", "Negotiation"),
    ("done", "Done"),
    ("cancel", "Cancelled"),
]

class FootballTransfer(models.Model):
    _name = "football.transfer"
    _description = "Player Transfer"

    name = fields.Char(compute="_compute_name", store=True)
    player_id = fields.Many2one("football.player", required=True)
    selling_team_id = fields.Many2one("football.team", required=True)
    buying_team_id = fields.Many2one("football.team", required=True)
    transfer_fee = fields.Monetary(currency_field="company_currency_id")
    state = fields.Selection(TRANSFER_STATE, default="draft")
    date = fields.Date(default=fields.Date.today())
    company_currency_id = fields.Many2one(
        "res.currency", default=lambda self: self.env.company.currency_id.id,
    )

    @api.depends("player_id", "buying_team_id")
    def _compute_name(self):
        for rec in self:
            rec.name = f"{rec.player_id.name} ➜ {rec.buying_team_id.name}"