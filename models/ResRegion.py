from odoo import models, fields

class ResRegion(models.Model):
    _name = 'res.region'
    _description = "Customer Region Description"
    _rec_name = 'name'
    name = fields.Char(string="Region Name", required=True)
    code = fields.Char(string="Region Code")
    partner_ids = fields.One2many('res.partner', 'region_id', string="Partners")

