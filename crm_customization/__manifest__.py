{
    'name': 'CRM Opportunity Qualification',
    'version': '20.0.1.0.0',
    'category': 'Sales/CRM',
    'summary': 'CRM Opportunity Qualification Workspace',

    'depends': [
        'crm',
        'product',
    ],

    'data': [
    'views/crm_lead_views.xml',
    'views/crm_kanban_views.xml',
    'views/crm_search_views.xml',
    'views/crm_calendar_views.xml',
    'views/crm_analysis_views.xml',
],

    'installable': True,
    'application': True,
}
