from odoo import models, fields

class OnlineQuiz(models.Model):
    _name = 'online.quiz'
    _description = 'Quiz'

    name = fields.Char(string='Quiz Title', required=True)
    lesson_id = fields.Many2one('online.lesson', string='Related Lesson', required=True)
    question_ids = fields.One2many('online.question', 'quiz_id', string='Questions')


class OnlineQuestion(models.Model):
    _name = 'online.question'
    _description = 'Quiz Question'

    question_text = fields.Text(string='Question', required=True)
    option_a = fields.Char(string='Option A', required=True)
    option_b = fields.Char(string='Option B', required=True)
    option_c = fields.Char(string='Option C', required=True)
    option_d = fields.Char(string='Option D', required=True)
    correct_option = fields.Selection([
        ('a', 'A'),
        ('b', 'B'),
        ('c', 'C'),
        ('d', 'D'),
    ], string='Correct Option', required=True)
    quiz_id = fields.Many2one('online.quiz', string='Quiz', required=True)
