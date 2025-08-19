from odoo import models, fields, api

class ElearnStudent(models.Model):
    _name = 'elearn.student'
    _description = 'E-learning Student'

    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email')
    enrolled_course_ids = fields.One2many('elearn.enrollment', 'student_id', string='Enrolled Courses')


class ElearnEnrollment(models.Model):
    _name = 'elearn.enrollment'
    _description = 'Course Enrollment'

    student_id = fields.Many2one('elearn.student', string='Student', required=True)
    course_id = fields.Many2one('online.course', string='Course', required=True)
    enrollment_date = fields.Date(string='Enrollment Date', default=fields.Date.today)
    completed_lessons = fields.Many2many('online.lesson', string='Completed Lessons', domain="[('course_id','=',course_id)]")
    is_completed = fields.Boolean(string='Course Completed', compute='_compute_is_completed', store=True)
    certificate_generated = fields.Boolean(string='Certificate Issued', default=False)

    @api.depends('completed_lessons')
    def _compute_is_completed(self):
        for record in self:
            total_lessons = self.env['online.lesson'].search_count([('course_id', '=', record.course_id.id)])
            completed = len(record.completed_lessons)
            record.is_completed = total_lessons > 0 and total_lessons == completed
