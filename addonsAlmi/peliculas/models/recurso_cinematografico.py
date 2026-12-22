# -*- coding: utf-8 -*-

from odoo import fields, models, api

class RecursoCinematografico(models.Model):
    _name = 'recurso.cinematografico'
    _description = 'Recurso Model'

    name = fields.Char(string='Recurso')
    descripcion = fields.Char(string='Descripcion')
    precio = fields.Float(string='Precio')
    contacto_id = fields.Many2one(comodel_name='res.partner', domain = "[('is_company', '=', True)]")
    imagen = fields.Binary(string='Imagen')