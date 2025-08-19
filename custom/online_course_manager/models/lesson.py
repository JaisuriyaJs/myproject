from odoo import models, fields

class OnlineLesson(models.Model):
    _name = 'online.lesson'
    _description = 'Lesson for Online Course'

    name = fields.Char(string='Lesson Title', required=True)
    content_type = fields.Selection([
        ('video', 'Video'),
        ('pdf', 'PDF'),
        ('text', 'Text'),
    ], string='Content Type', required=True, default='text')
    content_url = fields.Char(string='Content Link or Text (YouTube URL, PDF path, etc.)')
    sequence = fields.Integer(string='Sequence')
    course_id = fields.Many2one('online.course', string='Course', required=True)
