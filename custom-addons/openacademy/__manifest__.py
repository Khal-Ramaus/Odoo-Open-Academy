{
    'name': 'Open Academy',
    'summary': 'Manajemen pelatihan untuk Open Academy',
    'description': """
Open Academy Module to manage training sessions and courses.
    """,
    'author': 'Haikal', 
    'website': 'http://www.yourcompany.com',
    'category': 'Uncategorized',
    'version': '17.0.0.1',

    # Any modules necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'views/views.xml',
        'security/openacademy_groups.xml',
        'security/ir.model.access.csv',
        'security/openacademy_rules.xml',
        
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}