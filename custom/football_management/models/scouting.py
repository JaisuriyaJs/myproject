from odoo import fields, models

class FootballScouting(models.Model):
    _name = "football.scouting"
    _description = "Scouting Report"

    name = fields.Char(required=True)
    player_name = fields.Char(required=True)
    position = fields.Char()
    age = fields.Integer()
    nationality = fields.Char()
    strengths = fields.Text()
    weaknesses = fields.Text()
    potential_rating = fields.Integer()
    report_date = fields.Date(default=fields.Date.today())
    scout_id = fields.Many2one("res.users", default=lambda self: self.env.user)