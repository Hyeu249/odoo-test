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
        parent_id = self.env["ir.ui.menu"].create({"name": self.name})
        action = self.create_action(parent_id.id, self.name)

        self.env["ir.ui.menu"].create(
            {
                "name": "Menu",
                "parent_id": parent_id.id,
                "action": f"ir.actions.act_window,{action.id}",
            }
        )

        action_add_sheet_id = self.env.ref("studio.action_studio_add_sheet_wiz")
        self.env["ir.ui.menu"].create(
            {
                "name": "Add Sheet",
                "parent_id": parent_id.id,
                "action": f"ir.actions.act_window,{action_add_sheet_id.id}",
            }
        )

    def create_action(self, parent_menu_id, parent_domain):
        action_discuss_id = self.env.ref("mail.action_discuss").id

        # Tạo action
        action = self.env["ir.actions.act_window"].create(
            {
                "name": "Menu",
                "type": "ir.actions.act_window",
                "res_model": "ir.ui.menu",
                "view_mode": "list,form",
                "context": {
                    "default_parent_id": parent_menu_id,
                    "default_action": f"ir.actions.client,{action_discuss_id}",
                },
                "domain": f"[('parent_id.name', '=', '{parent_domain}')]",
            }
        )

        return action
