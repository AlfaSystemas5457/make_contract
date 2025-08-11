# -*- coding: utf-8 -*-
from odoo import models, fields, api


class HrEmployee(models.Model):
    _inherit = 'hr.contract.type'

    contract_body = fields.Html(
        string='Cuerpo del contrato',
        sanitize='email_outgoing',
        render_engine='qweb',
        render_model='hr.employee',
        store=True
    )
