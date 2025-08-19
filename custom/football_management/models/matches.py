from odoo import api, fields, models

MATCH_TYPE = [
    ("league", "League"),
    ("friendly", "Friendly"),
    ("knockout", "Knockout"),
]

class FootballMatch(models.Model):
    _name = "football.match"
    _description = "Football Match"

    name = fields.Char(compute="_compute_name", store=True)
    match_type = fields.Selection(MATCH_TYPE, default="league")
    match_date = fields.Datetime(required=True)
    stadium = fields.Char()
    referee_id = fields.Many2one("football.referee")

    tournament_id = fields.Many2one("football.tournament")

    home_team_id = fields.Many2one("football.team", required=True)
    away_team_id = fields.Many2one("football.team", required=True)
    home_score = fields.Integer(default=0)
    away_score = fields.Integer(default=0)

    player_stat_ids = fields.One2many("football.player.stat", "match_id")

    @api.depends("home_team_id", "away_team_id", "match_date")
    def _compute_name(self):
        for rec in self:
            if rec.home_team_id and rec.away_team_id and rec.match_date:
                rec.name = f"{rec.home_team_id.name} vs {rec.away_team_id.name} ({rec.match_date.date()})"
            else:
                rec.name = "New Match"

    def action_confirm_result(self):
        # Auto create / update player stats lines – extend as needed
        pass


