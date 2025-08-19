from odoo import http
from odoo.http import request

class AlanOtpLoginController(http.Controller):

    @http.route(['/web/otp/login'], type='http', auth='public', website=True, csrf=False)
    def otp_login_page(self, **kwargs):
        return request.render('alan_otp_login.otp_login_page', {})

    @http.route(['/web/otp/send'], type='json', auth='public', website=True, csrf=False)
    def send_otp(self, phone):
        otp = '1234'  # Replace with real generated OTP
        request.session['otp'] = otp
        request.session['phone'] = phone
        return {'status': 'sent'}

    @http.route(['/web/otp/verify'], type='json', auth='public', website=True, csrf=False)
    def verify_otp(self, otp):
        if otp == request.session.get('otp'):
            phone = request.session.get('phone')
            user = request.env['res.users'].sudo().search([('phone', '=', phone)], limit=1)
            if not user:
                user = request.env['res.users'].sudo().create({
                    'name': phone,
                    'login': phone,
                    'phone': phone,
                    'groups_id': [(6, 0, [request.env.ref('base.group_portal').id])],
                })
            request.session.uid = user.id
            return {'status': 'success'}
        return {'status': 'fail'}