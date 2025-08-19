{
    'name': 'Alan Technologies OTP Login',
    'version': '18.0.1.0.0',
    'summary': 'Login and signup using mobile number and OTP',
    'description': 'Allows users to login or register on website using mobile number and OTP instead of email/password.',
    'category': 'Website',
    'author': 'Alan Technologies LLP',
    'website': 'https://alantechnologies.com',
    'license': 'AGPL-3',
    'depends': ['website', 'auth_signup', 'base_setup'],
    'data': [
        'views/otp_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'alan_otp_login/static/src/css/otp.css',
        ],
    },
    'installable': True,
    'application': True,
}