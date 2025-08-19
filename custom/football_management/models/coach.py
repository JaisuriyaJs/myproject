from odoo import api, fields, models

class FootballCoach(models.Model):
    _name = "football.coach"
    _description = "Football Coach"

    name = fields.Char(required=True)
    image_1920 = fields.Image()
    nationality = fields.Char()
    team_ids = fields.One2many("football.team", "coach_id")
