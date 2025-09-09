# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from ..models import const
from odoo.exceptions import ValidationError


class CreateMenu(models.TransientModel):
    _name = "studio.create.menu.wiz"
    _description = "Create Menu"

    # core ram
    name = fields.Char("Name", tracking=True)
    description = fields.Char("Description", tracking=True)

    def create_menu(self):
        self.ensure_one()
        raise ValidationError("Whats up")
