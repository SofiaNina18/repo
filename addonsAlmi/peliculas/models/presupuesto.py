# -*- coding: utf-8 -*-
import logging
from email.policy import default

from odoo import fields, models, api
from odoo.exceptions import UserError
from odoo.tools.safe_eval import datetime

logger = logging.getLogger(__name__)

class Presupuesto(models.Model):
    _name = 'presupuesto'
    #_inherit = ['mail.thread', 'mail.activity.mixin', 'image.mixin']

    name = fields.Char()
    clasificacion = fields.Selection( selection = [
        ('G', 'G'),
        ('PG', 'PG'),
        ('PG_13', 'PG_13'),
        ('R', 'R'),
        ('NC-17', 'NC-17'),
    ], string='Clasificacion')
    dsc_clasificacion = fields.Char(string='Descripcion clasificacion')
    fch_estreno = fields.Date(string='Fecha de estreno')
    vista_general = fields.Text(string='Descripcion')
    libro_filename = fields.Char(string='Nombre del libro')
    puntuacion = fields.Integer(string='Puntuacion', related='puntuacion2')
    puntuacion2 = fields.Integer(string='Puntuacion2')
    active = fields.Boolean(string='Activo', default = True)

    director_id = fields.Many2one(comodel_name='res.partner', string='Director')
    categoria_director_id = fields.Many2one(comodel_name='res.partner.category', string='Categoria Director',
                                            default= lambda self: self.env.ref('peliculas.category_director'))
    generos_id = fields.Many2many(comodel_name='genero', string='Generos')
    descripcion = fields.Text(string='Descripcion')
    link_trailer = fields.Char(string='Trailer')
    es_libro = fields.Boolean(string='Version libro')
    libro = fields.Binary(string='Libro')

    state = fields.Selection(selection = [
        ('borrador', 'Borrador'),
        ('aprobado', 'Aprobado'),
        ('cancelado', 'Cancelado'),
    ], default='borrador', string='Estado', copy=False)
    fch_aprobado = fields.Datetime(string='Fecha de aprobado', copy=False)
    num_presupuesto = fields.Char(string='Numero de presupuesto', copy=False)

    fch_creacion = fields.Datetime(string='Fecha de creacion', copy=False, default = lambda self:fields.Datetime.now())
    categoria_actor_id = fields.Many2one(
        comodel_name='res.partner.category',
        string='Categoria actor',
        default = lambda self: self.env.ref('peliculas.category_actor')
    )
    actor_ids = fields.Many2many(comodel_name='res.partner', string='Actores')
    opinion = fields.Html(string='Opinion')

    detalle_ids = fields.One2many(comodel_name='presupuesto.detalle', inverse_name="presupuesto_id", string='Detalles')
    currency_id = fields.Many2one(comodel_name='res.currency', string='Moneda', default=lambda self: self.env.company.currency_id.id)



    terminos = fields.Text(string='Terminos')
    base = fields.Monetary(string='Base imponible', compute= '_compute_total')
    impuestos = fields.Monetary(string='Impuestos', compute= '_compute_total')
    total= fields.Monetary(string='Total', compute= '_compute_total')

    @api.depends('detalle_ids', 'detalle_ids.importe')
    def _compute_total(self):
        for record in self:
            sub_total = 0
            for linea in record.detalle_ids:
                sub_total += linea.importe
            record.base = sub_total
            record.impuestos = sub_total * 0.21
            record.total = sub_total * 1.21

    def aprobar_presupuesto(self):
        logger.info('************Entrando en aprobar presupuesto******')
        self.state = 'aprobado'
        self.fch_aprobado = fields.Datetime.now()
        logger.info('************Saliendo en aprobar presupuesto********')

    def cancelar_presupuesto(self):
        logger.info('************Entrando en cancela presupuesto********')
        self.state = 'cancelado'
        logger.info('************Saliendo en cancela presupuesto********')

    def unlink(self):
        for record in self:
            if record.state != 'cancelado':
                raise UserError("************No se puede eliminar********")
        return super().unlink()

    @api.model
    def create(self, variables):
        logger.info("-----Create: {0}".format(variables))
        sequence_obj = self.env['ir.sequence']
        correlativo = sequence_obj.next_by_code('secuencia.presupuesto.pelicula')
        variables['num_presupuesto']= correlativo
        return super(Presupuesto,self).create(variables)

    def write(self, variables):
        if 'clasificacion' in variables:
            raise UserError('La clasificacion no se puede editar')
        return super(Presupuesto, self).write(variables)

    def copy(self, default=None):
        default = dict(default or {})
        default['name'] = self.name + "(Copia)"
        return super(Presupuesto, self).copy(default)

    @api.onchange('clasificacion')
    def _onchange_clasificacion(self):
        if self.clasificacion:
            if self.clasificacion == 'G':
                self.dsc_clasificacion = 'Publico general'
            if self.clasificacion == 'PG':
                self.dsc_clasificacion = 'Se recomienda compania de un adulto'
            if self.clasificacion == 'PG_13':
                self.dsc_clasificacion = 'Mayores de 13'
            if self.clasificacion == 'R':
                self.dsc_clasificacion = 'En compania de adultos'
            if self.clasificacion == 'NC-17':
                self.dsc_clasificacion = 'Mayores de 18'
        else:
            self.dsc_clasificacion = False

class PresupuestoDetalle(models.Model):
    _name = 'presupuesto.detalle'

    presupuesto_id = fields.Many2one(comodel_name='presupuesto', string='Presupuesto')
    name = fields.Many2one(comodel_name='recurso.cinematografico', string='Recurso')
    descripcion = fields.Char(string='Descripcion', related='name.descripcion')
    contacto_id = fields.Many2one(comodel_name='res.partner',string='Contacto', related='name.contacto_id')
    imagen = fields.Binary(string='Imagen', related='name.imagen')
    cantidad = fields.Float(string='Cantidad', default=1.0)
    precio = fields.Float(string='Precio')
    importe = fields.Monetary(string='Importe')
    currency_id = fields.Many2one(comodel_name='res.currency', string='Moneda', related='presupuesto_id.currency_id')


    @api.onchange('name')
    def _onchange_name(self):
        if self.name:
            self.precio = self.name.precio

    @api.onchange('precio', 'cantidad')
    def _onchange_precio(self):
        self.importe = self.cantidad * self.precio
