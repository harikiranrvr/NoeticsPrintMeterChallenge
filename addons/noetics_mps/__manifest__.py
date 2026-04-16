{
    'name': 'Noetics Managed Print Meter Integration',
    'summary': 'Integrate and manage printer meter readings for billing',
    'version': '1.0',
    'author': 'Noetics',
    'category': 'Operations',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/printer_views.xml',
        'views/meter_reading_views.xml',
        'views/cron.xml',
    ],
    'installable': True,
    'application': True,
}
