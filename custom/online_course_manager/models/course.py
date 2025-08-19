from odoo import models, fields

class OnlineCourse(models.Model):
    _name = 'online.course'
    _description = 'Online Course'

    name = fields.Char(string='Course Title', required=True)
    description = fields.Text(string='Course Description')
    category = fields.Selection([
        ('programming', 'Programming'),
        ('design', 'Design'),
        ('business', 'Business'),
        ('math', 'Mathematics'),
        ('language', 'Language'),
    ], string='Category')
    difficulty = fields.Selection([
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ], string='Difficulty Level', default='beginner')
    instructor_id = fields.Many2one('res.users', string='Instructor')
    lesson_ids = fields.One2many('online.lesson', 'course_id', string='Lessons')
