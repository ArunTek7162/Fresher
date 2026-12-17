from odoo import fields, models


class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'Student'
    _order = 'name'
    name = fields.Char(string='Student Name', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')

    
    roll_no = fields.Integer(string='Roll No')

    
    dob = fields.Date(string='Date of Birth')
    admission_date = fields.Date(
        string='Admission Date',
        default=fields.Date.context_today,
    )

    gender = fields.Selection(
        selection=[
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        string='Gender',
    )
    active = fields.Boolean(string='Active', default=True)

    notes = fields.Text(string='Notes')

    photo = fields.Image(
        string='Photo',
        max_width=512,
        max_height=512,
    )

    class_id = fields.Many2one(
        'school.class',
        string="Class"
    )

    section_id = fields.Many2one(
        'school.section',
        string="Section"
    )