from odoo import models, fields


class MiModelo(models.Model):
    _name = "mi.modulo.item"
    _description = "Item de Mi Módulo"

    name = fields.Char(string="Nombre", required=True)
    description = fields.Text(string="Descripción")
