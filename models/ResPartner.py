from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'
    region_id = fields.Many2one('res.region', string="Region")
    is_user = fields.Boolean(
        compute='_compute_is_user',
        store=False,
        readonly=True,
    )

    @api.depends_context('uid')
    def _compute_is_user(self):
        user_has_group = self.env.user.has_group(
            'partner_credit_region.group_edit_credit_limit'
        )
        for rec in self:
            rec.is_user = user_has_group