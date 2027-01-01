# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


# Extension of hr.job: ratio settings used as the defaults of the
# formation lines created by the Generate Formation wizard.
class HrJob(models.Model):
    _name = "hr.job"
    _inherit = [
        "hr.job",
    ]

    manpower_ratio = fields.Integer(
        string="Manpower Ratio",
        default=0,
        help="Number of drivers per one person of this job position. Zero "
        "means the job position does not use the ratio method.",
    )
    manpower_ratio_scope = fields.Selection(
        string="Manpower Ratio Scope",
        selection=[
            ("company", "Company"),
            ("department", "Planning Department"),
            ("job", "Selected Job Positions"),
        ],
        default="company",
        required=True,
        help="Which active employees are counted as drivers: the whole "
        "company, the department of the planning with its child "
        "departments, or selected job positions.",
    )
    manpower_ratio_job_ids = fields.Many2many(
        string="Manpower Ratio Job Positions",
        comodel_name="hr.job",
        relation="rel_hr_job_2_manpower_ratio_job",
        column1="job_id",
        column2="driver_job_id",
        help="Job positions whose active employees are counted as drivers "
        "when the scope is Selected Job Positions.",
    )

    @api.constrains("manpower_ratio")
    def _check_manpower_ratio(self):
        """Reject a negative manpower ratio.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_manpower_ratio_condition():
                error_message = (
                    _(
                        """
Context: Create or update a job position
Database ID: %s
Problem: Manpower ratio must not be negative
Solution: Set the manpower ratio to 0 or more
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_manpower_ratio_condition(self):
        """Tell whether the manpower ratio is zero or more.

        :return: True when valid; never raises
        """
        self.ensure_one()
        return self.manpower_ratio >= 0
