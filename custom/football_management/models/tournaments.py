from odoo import api, fields, models

TOURNAMENT_TYPE = [
    ("league", "League"),
    ("cup", "Cup"),
    ("knockout", "Knockout"),
]

class FootballTournament(models.Model):
    _name = "football.tournament"
    _description = "Football Tournament"

    name = fields.Char(required=True)
    type = fields.Selection(TOURNAMENT_TYPE, default="league", required=True)
    start_date = fields.Date()
    end_date = fields.Date()
    match_ids = fields.One2many("football.match", "tournament_id")
    winner_id = fields.Many2one("football.team")
    runner_up_id = fields.Many2one("football.team")

    standings_json = fields.Json(string="Standings", compute="_compute_standings")

    def _compute_standings(self):
        # Very simplified league standing calculation
        for t in self:
            table = {}
            for m in t.match_ids:
                for team, goals_scored, goals_conceded in [
                    (m.home_team_id, m.home_score, m.away_score),
                    (m.away_team_id, m.away_score, m.home_score),
                ]:
                    table.setdefault(team.id, {"played": 0, "won": 0, "draw": 0, "lost": 0, "gf": 0, "ga": 0, "points": 0})
                    stats = table[team.id]
                    stats["played"] += 1
                    stats["gf"] += goals_scored
                    stats["ga"] += goals_conceded
                    if goals_scored > goals_conceded:
                        stats["won"] += 1
                        stats["points"] += 3
                    elif goals_scored == goals_conceded:
                        stats["draw"] += 1
                        stats["points"] += 1
                    else:
                        stats["lost"] += 1
            t.standings_json = table
