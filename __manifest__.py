# -*- coding: utf-8 -*-
{
    'name': 'Generar contratos',
    'version': '18.0.1.0',
    'description': 'Module para generar contratos de trabajo',
    'summary': 'Modulo para generar contratos de trabajo',
    'author': 'DGV',
    # 'website': '',
    'license': 'LGPL-3',
    'category': 'Human Resources',
    'depends': [
        'hr',
        'hr_contract',
    ],
    'data': [
        'report/report.xml',
        'views/templates.xml',
        'views/contract_view.xml',
        'views/add_body_contract.xml',
    ],
    'auto_install': False,
    'application': False,
}
