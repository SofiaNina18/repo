# -*- coding: utf-8 -*-
{
    'name': 'Modulo de peliculas',
    'version': '1.0',
    'depends': ['base', 'mail', 'contacts'],
    'author': 'Almi',
    'category': 'Peliculas',
    'website': 'https://www.almi.eus',
    'description': 'Modulo para hacer presupuestos de peliculas',
    'data': [
        'views/menu.xml',
        'wizard/update_wizard_views.xml',
        'views/presupuesto_views.xml',
        'data/categoria.xml',
        'data/secuencia.xml',
        'security/security.xml',
        'security/ir.model.access.csv',

    ],
}