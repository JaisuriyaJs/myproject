from odoo import fields, models

class FootballPlayerStat(models.Model):
    _name = "football.player.stat"
    _description = "Player Match Statistics"

    player_id = fields.Many2one("football.player", required=True)
    match_id = fields.Many2one("football.match", required=True)
    team_id = fields.Many2one(related="player_id.team_id", store=True)

    goals = fields.Integer(default=0)
    assists = fields.Integer(default=0)
    minutes_played = fields.Integer(default=0)
    yellow_cards = fields.Integer(default=0)
    red_cards = fields.Integer(default=0)

    _sql_constraints = [
        ("unique_player_match", "unique(player_id, match_id)", "Player already has stats for this match")
    ]
