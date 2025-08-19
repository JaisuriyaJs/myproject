from odoo import api, fields, models

class FootballTeam(models.Model):
    _name = "football.team"
    _description = "Football Team"

    name = fields.Char(required=True)
    team_code = fields.Char(readonly=True, copy=False)
    image_1920 = fields.Image(string="Logo")
    coach_id = fields.Many2one("football.coach")
    captain_id = fields.Many2one("football.player")
    established_year = fields.Integer()

    player_ids = fields.One2many("football.player", "team_id")
    match_ids = fields.One2many("football.match", "home_team_id")

    @api.model
    def create(self, vals):
        if not vals.get("team_code"):
            vals["team_code"] = self.env["ir.sequence"].next_by_code("football.team")
        return super().create(vals)
