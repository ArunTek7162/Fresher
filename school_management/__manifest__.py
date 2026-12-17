{
    'name': 'School Management',
    'version': '1.0',
    'summary': 'Manage School Details',
    'description': 'School Management Custom Module',
    'category': 'Education',
    'author': 'Adithya',
    'license': 'LGPL-3',
    'depends': ['base'],

    'data': [
        'security/ir.access.csv',

        'views/school_section_views.xml',
        'views/school_subject_views.xml',
        'views/school_class_views.xml',
        'views/school_student_views.xml',
        'views/school_teacher_views.xml',

        'views/menu_views.xml',
    ],

    'installable': True,
    'application': True,
}
