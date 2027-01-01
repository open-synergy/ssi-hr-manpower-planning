# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


# Extension of manpower_planning_formation: adds the Ratio calculation
# method, which divides the number of active driver employees by the
# ratio and rounds up.
class ManpowerPlanningFormation(models.Model):
    _name = "manpower_planning_formation"
    _inherit = [
        "manpower_planning_formation",
    ]

    calculation_method = fields.Selection(
        selection_add=[
            ("ratio", "Ratio"),
        ],
        ondelete={"ratio": "set default"},
    )
    ratio = fields.Integer(
        string="Ratio",
        help="Number of drivers per one person of the job position. It is "
        "used by the Ratio method and must be greater than zero.",
    )
    ratio_scope = fields.Selection(
        string="Ratio Scope",
        selection=[
            ("company", "Company"),
            ("department", "Planning Department"),
            ("job", "Selected Job Positions"),
        ],
        default="company",
        required=True,
        help="Which active employees are counted as drivers by the Ratio "
        "method: the whole company, the department of the planning with "
        "its child departments, or selected job positions.",
    )
    ratio_job_ids = fields.Many2many(
        string="Ratio Job Positions",
        comodel_name="hr.job",
        relation="rel_mpp_formation_2_ratio_job",
        column1="formation_id",
        column2="job_id",
        help="Job positions whose active employees are counted as drivers "
        "when the scope is Selected Job Positions. Only the main job "
        "position of an employee is taken into account.",
    )
    ratio_driver_quantity = fields.Integer(
        string="Driver Quantity",
        readonly=True,
        help="Number of driver employees counted by the last Calculate of "
        "the Ratio method.",
    )

    @api.constrains("calculation_method", "ratio")
    def _check_ratio(self):
        """Reject a Ratio line without a ratio greater than zero.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_ratio_condition():
                error_message = (
                    _(
                        """
Context: Create or update a manpower planning formation line
Database ID: %s
Problem: Ratio must be greater than zero
Solution: Enter the number of drivers per one person
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_ratio_condition(self):
        """Tell whether a Ratio line has a ratio greater than zero.

        :return: True when valid or the method is not Ratio; never raises
        """
        self.ensure_one()
        if self.calculation_method != "ratio":
            return True
        return self.ratio > 0

    @api.constrains("calculation_method", "ratio_scope", "ratio_job_ids")
    def _check_ratio_job(self):
        """Reject a Ratio line of the job scope without job positions.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_ratio_job_condition():
                error_message = (
                    _(
                        """
Context: Create or update a manpower planning formation line
Database ID: %s
Problem: The Selected Job Positions scope has no job position
Solution: Select the job positions counted as drivers
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_ratio_job_condition(self):
        """Tell whether a job scoped Ratio line has job positions.

        :return: True when valid or not applicable; never raises
        """
        self.ensure_one()
        if self.calculation_method != "ratio" or self.ratio_scope != "job":
            return True
        return bool(self.ratio_job_ids)

    def _prepare_calculation_values(self):
        """Build the values of the Calculate button for a Ratio line.

        The target is the number of driver employees divided by the
        ratio, rounded up.

        :return: dict with ``quantity`` and ``ratio_driver_quantity``,
            or the values of ``super()`` for other methods
        """
        self.ensure_one()
        if self.calculation_method != "ratio":
            return super()._prepare_calculation_values()
        driver = self.env["hr.employee"].search_count(self._get_ratio_driver_criteria())
        return {
            # Integer ceiling division, free of float rounding.
            "quantity": -(-driver // self.ratio),
            "ratio_driver_quantity": driver,
        }

    def _get_ratio_driver_criteria(self):
        """Build the domain of the employees counted as drivers.

        Extension point: override to add more filters or scopes.

        :return: search domain of the active driver employees of the
            company of the planning
        """
        self.ensure_one()
        planning = self.planning_id
        criteria = [
            ("company_id", "=", planning.company_id.id),
            ("active", "=", True),
        ]
        if self.ratio_scope == "department":
            criteria.append(("department_id", "child_of", planning.department_id.id))
        elif self.ratio_scope == "job":
            criteria.append(("job_id", "in", self.ratio_job_ids.ids))
        return criteria
