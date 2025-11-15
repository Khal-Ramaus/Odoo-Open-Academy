from odoo import models, fields

class AddAttendeesWizard(models.TransientModel):
    _name = 'openacademy.add_attendees_wizard'
    _description = 'Wizard to add attendees to sessions'
    session_id = fields.Many2one('openacademy.session', string='Session')
    partner_ids = fields.Many2many('res.partner', string='Attendees')
    session_ids = fields.Many2many('openacademy.session', string='Sessions')

    def add_attendees(self):
        sessions = self.session_ids if self.session_ids else self.env['openacademy.session'].browse(self.session_id.id)
        for session in sessions:
            for partner in self.partner_ids:
                if partner not in session.attendee_ids:
                    session.attendee_ids = [(4, partner.id)]