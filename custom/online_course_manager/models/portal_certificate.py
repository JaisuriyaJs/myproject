from odoo import http
from odoo.http import request

class ElearnCertificatePortal(http.Controller):

    @http.route('/my/certificates', type='http', auth='user', website=True)
    def my_certificates(self):
        certificates = request.env['elearn.certificate'].search([
            ('enrollment_id.student_id.user_id', '=', request.env.user.id)
        ])
        return request.render('your_module_name.portal_my_certificates', {
            'certificates': certificates,
        })

    @http.route('/my/certificate/<int:certificate_id>/download', type='http', auth='user', website=True)
    def download_certificate(self, certificate_id):
        certificate = request.env['elearn.certificate'].sudo().browse(certificate_id)
        if certificate.enrollment_id.student_id.user_id.id != request.env.user.id:
            return request.not_found()
        pdf = request.env.ref('your_module_name.action_report_certificate')._render_qweb_pdf(certificate.id)[0]
        pdfhttpheaders = [('Content-Type', 'application/pdf'), ('Content-Length', len(pdf))]
        return request.make_response(pdf, headers=pdfhttpheaders)
