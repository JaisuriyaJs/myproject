from odoo import fields, models

class FootballInjury(models.Model):
    _name = "football.injury"
    _description = "Player Injury"

    player_id = fields.Many2one("football.player", required=True)
    name = fields.Char(required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date()
    description = fields.Text()
    is_active = fields.Boolean(compute="_compute_is_active", store=True)

    @api.depends("start_date", "end_date")
    def _compute_is_active(self):
        today = fields.Date.today()
        for rec in self:
            rec.is_active = rec.start_date and not rec.end_date or (rec.start_date <= today <= rec.end_date)