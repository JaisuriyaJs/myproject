{
    'name': 'Online Course Manager',
    'version': '1.0',
    'author': 'Alan Technologies',
    'summary': 'Manage Online Courses, Lessons and Quizzes',
    'sequence': 10,
    'description': """A simple e-learning platform module to manage courses, lessons, quizzes, and student enrollments.""",
    'category': 'Productivity',
    'website': 'https://alantechnologies.in/',
    'depends': [],
    'data': [
        "security/ir.model.access.csv",
        "views/course_views.xml",
        "views/lesson_views.xml",
        "views/quiz_views.xml",
        "views/student_views.xml",
        "views/certificate_views.xml",
        "views/certificate_report.xml",
        # "views/certificate_email_template.xml"
        # "views/portal_my_certificates.xml"
    ],
    'demo': [],
    'qweb' : [],
    'installable': True,
    'application': True,
    'auto_install' : False,
    'license': 'LGPL-3',
}