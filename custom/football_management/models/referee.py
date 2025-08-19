from odoo import fields, models

class FootballReferee(models.Model):
    _name = "football.referee"
    _description = "Match Referee"

    name = fields.Char(required=True)
    nationality = fields.Char()
    match_ids = fields.One2many("football.match", "referee_id")