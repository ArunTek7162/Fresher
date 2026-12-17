from odoo import models, fields


class SchoolTeacher(models.Model):
    _name = 'school.teacher'
    _description = 'School Teacher'

    name = fields.Char(string="Teacher Name", required=True)
    email = fields.Char(string="Email")

    subject_ids = fields.Many2many(
        'school.subject',
        string="Subjects"
    )