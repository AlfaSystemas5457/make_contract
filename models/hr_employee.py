from odoo import models, fields, api
from odoo.exceptions import UserError
import base64
from lxml import etree


class HrContract(models.Model):
    _inherit = 'hr.contract'

    def action_generate_contract_pdf(self):
        for contract in self:
            employee = contract.employee_id
            contract_type = contract.contract_type_id

            if not employee:
                raise UserError("El contrato no tiene empleado asignado.")

            if not contract_type or not contract_type.contract_body:
                raise UserError(
                    "El tipo de contrato no tiene una plantilla definida.")

            qweb = self.env['ir.qweb']
            html_template_str = contract_type.contract_body

            try:
                html_etree = etree.fromstring(html_template_str)
            except Exception as e:
                raise UserError(
                    f"Error al parsear el cuerpo del contrato como plantilla QWeb: {e}")

            rendered_contract_body = qweb._render(html_etree, {
                'employee': employee,
                'contract': contract,
            })

            return self.env.ref('make_contract.employee_contract_report').report_action(
                contract,
                data={'rendered_contract_body': rendered_contract_body}
            )
