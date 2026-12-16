from odoo import models, fields, api
from odoo.exceptions import ValidationError


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    
    qualification_status = fields.Selection([
        ('not_reviewed', 'Not Reviewed'),
        ('qualified', 'Qualified'),
        ('not_qualified', 'Not Qualified'),
    ], string='Qualification Status',
       default='not_reviewed',
       tracking=True)

    
    customer_contact_id = fields.Many2one(
        'res.partner',
        string='Customer Contact',
        domain="[('id', 'child_of', partner_id)]"
    )

    interested_product_ids = fields.Many2many(
        'product.product',
        string='Interested Products'
    )

    customer_need = fields.Text(
        string='Customer Need'
    )

    expected_decision_date = fields.Date(
        string='Expected Decision Date'
    )

   
    next_followup_date = fields.Date(
        string='Next Follow-up Date'
    )

    
    not_qualification_reason = fields.Text(
        string='Reason for Not Qualifying'
    )

   
    is_followup_overdue = fields.Boolean(
        string='Follow-up Overdue',
        compute='_compute_followup_overdue'
    )

    @api.depends('next_followup_date')
    def _compute_followup_overdue(self):
        today = fields.Date.today()

        for record in self:
            record.is_followup_overdue = bool(
                record.next_followup_date
                and record.next_followup_date < today
            )

    @api.constrains(
        'qualification_status',
        'partner_id',
        'customer_contact_id',
        'customer_need',
        'interested_product_ids',
        'expected_decision_date',
        'not_qualification_reason'
    )
    def _check_qualification_details(self):

        for record in self:

            if record.qualification_status == 'qualified':

                if not record.partner_id:
                    raise ValidationError(
                        "Please select a Customer."
                    )

                if not record.customer_contact_id:
                    raise ValidationError(
                        "Please select a Customer Contact."
                    )

                if not record.customer_need:
                    raise ValidationError(
                        "Please enter Customer Need."
                    )

                if not record.interested_product_ids:
                    raise ValidationError(
                        "Please select at least one Product/Service."
                    )

                if not record.expected_decision_date:
                    raise ValidationError(
                        "Please enter Expected Decision Date."
                    )

                if (
                    record.customer_contact_id.commercial_partner_id
                    != record.partner_id.commercial_partner_id
                ):
                    raise ValidationError(
                        "The selected contact must belong to the customer."
                    )

            if record.qualification_status == 'not_qualified':

                if not record.not_qualification_reason:
                    raise ValidationError(
                        "Please enter Reason for Not Qualifying."
                    )
