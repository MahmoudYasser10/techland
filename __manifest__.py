{
    'name': 'partner_credit_region',
    'author': 'Mahmoud Yasser',
    'category': '',
    'version': '17.0.1.0.0',
    'depends': ['base', 'contacts', 'sale', 'account'],
    'data': [
        'security/credit_limit_groups.xml',
        'security/ir.model.access.csv',
        'views/base_menu.xml',
        'views/region_view.xml',
        'views/res_partner_view.xml',
    ],

    'application': True,

}
