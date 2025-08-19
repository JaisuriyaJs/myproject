from odoo import fields, models

class FootballTraining(models.Model):
    _name = "football.training"
    _description = "Training Session"

    name = fields.Char(required=True)
    date = fields.Datetime(required=True)
    team_id = fields.Many2one("football.team", required=True)
    coach_id = fields.Many2one(related="team_id.coach_id")
    player_ids = fields.Many2many("football.player", string="Participants")
    notes = fields.Text()