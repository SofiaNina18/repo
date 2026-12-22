# -*- coding: utf-8 -*-

from odoo import fields, models, api

class Jugador(models.Model):
    _name = 'jugador'
    _description = 'Jugador de baloncesto'

    name = fields.Char(string='Nombre', required=True)
    apellido1 = fields.Char(string='Primer apellido')
    apellido2 = fields.Char(string='Segundo apellido')
    altura = fields.Float(string='Altura')
    peso = fields.Float(string='Peso')
    posicion = fields.Selection(selection=[
        ('base', 'Base'),
        ('escolta', 'Escolta'),
        ('alero', 'Alero'),
        ('ala_pivot', 'Ala-pívot'),
        ('pivot', 'Pívot'),
    ], string='Posicion')
    foto = fields.Image(string='Foto')
    lesionado = fields.Boolean(string='Lesionado')
    contrato = fields.Binary(string='Contrato')
    contrato_filename = fields.Char(string='Nombre del contrato')
    contrado_id = fields.Integer(string='Contrato')
    contrato_filename = fields.Char(string='Nombre del contrato de jugador')
    active = fields.Boolean(string='Activo', default=True)

    franquicia_id = fields.Many2one(comodel_name='franquicia', string='Franquicia')






















