from odoo import api, fields, models

POSITIONS = [
    ("gk", "Goalkeeper"),
    ("cb", "Centre‑Back"),
    ("lb", "Left‑Back"),
    ("rb", "Right‑Back"),
    ("dm", "Defensive Midfielder"),
    ("cm", "Central Midfielder"),
    ("am", "Attacking Midfielder"),
    ("lw", "Left Winger"),
    ("rw", "Right Winger"),
    ("st", "Striker"),
]

class FootballPlayer(models.Model):
    _name = "football.player"
    _description = "Football Player"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True, tracking=True)
    player_code = fields.Char(readonly=True, copy=False)
    image_1920 = fields.Image()
    position = fields.Selection(POSITIONS, tracking=True)
    nationality = fields.Char()
    date_of_birth = fields.Date()
    team_id = fields.Many2one("football.team", tracking=True)
    height_cm = fields.Float(string="Height (cm)")
    weight_kg = fields.Float(string="Weight (kg)")

    # Contract
    contract_start_date = fields.Date()
    contract_end_date = fields.Date()
    salary = fields.Monetary(currency_field="company_currency_id")
    company_currency_id = fields.Many2one(
        "res.currency",
        string="Currency",
        default=lambda self: self.env.company.currency_id.id,
    )

    # Relations
    injury_ids = fields.One2many("football.injury", "player_id")
    stat_ids = fields.One2many("football.player.stat", "player_id")

    age = fields.Integer(compute="_compute_age", store=True)

    _sql_constraints = [
        ("unique_player_code", "unique(player_code)", "Player code must be unique!"),
    ]

    @api.model
    def create(self, vals):
        if not vals.get("player_code"):
            vals["player_code"] = self.env["ir.sequence"].next_by_code("football.player")
        return super().create(vals)

    @api.depends("date_of_birth")
    def _compute_age(self):
        today = fields.Date.today()
        for rec in self:
            rec.age = (
                today.year - rec.date_of_birth.year - (
                    (today.month, today.day) < (
                        rec.date_of_birth.month, rec.date_of_birth.day)
                )
            ) if rec.date_of_birth else 0
