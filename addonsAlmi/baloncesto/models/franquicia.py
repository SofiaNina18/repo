# -*- coding: utf-8 -*-

from odoo import fields, models, api

class Franquicia(models.Model):
    _name = 'franquicia'
    _description = 'Franquicia de baloncesto'

    name = fields.Char(string='Nombre', required=True)
    ciudad = fields.Char(string='Ciudad')
    presupuesto = fields.Float(string='Presupuesto')
    escudo = fields.Image(string='Escudo')
    estadio = fields.Char(string='Estadio')
    active = fields.Boolean(string='Activo', default=True)

    jugador_ids = fields.One2many(comodel_name='jugador', inverse_name='franquicia_id', string='Jugadores')
