from odoo import api, fields, models

class FootballAward(models.Model):
    _name = "football.award"
    _description = "Football Award"

    name = fields.Char(required=True)
    award_date = fields.Date(required=True)
    player_id = fields.Many2one("football.player")
    team_id = fields.Many2one("football.team")
    description = fields.Text()