from odoo import models, fields, api

class ElearnCertificate(models.Model):
    _name = 'elearn.certificate'
    _description = 'Course Completion Certificate'

    enrollment_id = fields.Many2one('elearn.enrollment', string='Enrollment', required=True)
    student_name = fields.Char(related='enrollment_id.student_id.name', store=True)
    course_name = fields.Char(related='enrollment_id.course_id.name', store=True)
    date_issued = fields.Date(string='Issued Date', default=fields.Date.today)

    @api.model
    def create_certificates_for_completed(self):
        enrollments = self.search([('is_completed', '=', True), ('certificate_generated', '=', False)])
        for e in enrollments:
            certificate = self.env['elearn.certificate'].create({
                'enrollment_id': e.id,
            })
            certificate.action_send_certificate_email()  # <-- SEND EMAIL
            e.certificate_generated = True

    def action_print_certificate(self):
        return self.env.ref('your_module_name.action_report_certificate').report_action(self)

    def action_send_certificate_email(self):
        template = self.env.ref('your_module_name.email_template_certificate')
        for record in self:
            template.send_mail(record.id, force_send=True)

