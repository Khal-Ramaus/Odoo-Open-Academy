from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Course(models.Model):
    _name = 'openacademy.course'
    _description = 'Open Academy Course'

    name = fields.Char(string='Title', required=True)
    description = fields.Text(string='Course Description')

    # A course has a responsible user; the value of that field is a record of the built-in model res.users
    responsible_id = fields.Many2one('res.users', ondelete='set null', string="Responsible", index=True, default=lambda self: self.env.user)

    # Using the inverse relational field one2many, modify the models to reflect the relation between courses and sessions.
    session_ids = fields.One2many('openacademy.session', 'course_id', string='Sessions')

    _sql_constraints =[
        (
            # CHECK that the course description and the course title are different
            'name_description_check',
            'CHECK(name != description)',
            'Title should be different than description'
        ),

        (    # Make the Course’s name UNIQUE
            'name_unique',
            'UNIQUE(name)',
            'Title must be unique'
        ),
    ]

    def copy(self, default=None):
        default = dict(default or {})
        for course in self:
            default['name'] = f"Copy of {course.name}"
        return super(Course, self).copy(default)


class Session(models.Model):
    _name = 'openacademy.session'
    _description = 'Open Academy Session'

    name = fields.Char(required=True)
    # Define the start_date default value as today (see Date).
    start_date = fields.Date(string="Start Date", default=fields.Date.today())
    duration = fields.Float(digits=(6, 2), help="Duration in days")
    seats = fields.Integer(string="Number of seats")
    # Add a field active in the class Session, and set sessions as active by default.
    active = fields.Boolean(default=True)
    

    # A session has an instructor; the value of that field is a record of the built-in model res.partner.
    instructor_id = fields.Many2one('res.partner', string="Instructor")

    # A session is related to a course; the value of that field is a record of the model openacademy.course and is required.
    course_id = fields.Many2one('openacademy.course', string='Course', required=True, ondelete='cascade')

    # Using the relational field many2many, modify the Session model to relate every session to a set of attendees. Attendees will be represented by partner records, so we will relate to the built-in model res.partner. Adapt the views accordingly.
    attendee_ids = fields.Many2many('res.partner', string="Attendees")

    taken_seats = fields.Float(string="Taken Seats %", compute='_compute_taken_seats', store=True)

    @api.depends('seats', 'attendee_ids')
    def _compute_taken_seats(self):
        """Add the percentage of taken seats to the Session model"""
        for record in self:
            if not record.seats:
                record.taken_seats = 0.0
            else:
                record.taken_seats = 100.0 * len(record.attendee_ids) / record.seats

    @api.onchange('seats', 'attendee_ids')
    def _verify_valid_seats(self):
        """Add an explicit onchange to warn about invalid values, like a negative number of seats, or more participants than seats."""
        if self.seats<0:
            return {
                'warning': {
                    'title': "Negative number of seats",
                    'message': "Number of seats must be positive",
                }
            }
        if self.seats<len(self.attendee_ids):
            return {
                'warning': {
                    'title': "More participants than seats",
                    'message': "Number of participants must be less then equal number of seats",
                }
            }

    # Add a constraint that checks that the instructor is not present in the attendees of his/her own session.
    @api.constrains('instructor_id', 'attendee_ids')
    def _check_instructor(self):
        for record in self:
            if record.instructor_id and record.instructor_id in record.attendee_ids:
                raise ValidationError("Instructor is not present in the attendees of his/her own session")




class Partner(models.Model):
    _inherit = 'res.partner'

    # add an instructor boolean field
    instructor = fields.Boolean("Is Instructor", default=False)

    # and a many2many field that corresponds to the session-partner relation
    session_ids = fields.Many2many('openacademy.session', string="Attended Sessions", readonly=True)


