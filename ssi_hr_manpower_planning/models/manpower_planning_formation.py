# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ManpowerPlanningFormation(models.Model):
    """
    Detail line of a manpower planning. One line states the target
    number of people of one job position the department needs, and the
    employees that fill the position as main or additional job. The
    employees are a snapshot written by the Generate Formation wizard,
    so the filled numbers do not follow later changes of the employees.
    """

    _name = "manpower_planning_formation"
    _description = "Manpower Planning - Formation"
    _order = "planning_id, id"

    planning_id = fields.Many2one(
        string="# Manpower Planning",
        comodel_name="manpower_planning",
        required=True,
        ondelete="cascade",
        help="Manpower planning document that owns this formation line.",
    )
    job_id = fields.Many2one(
        string="Job Position",
        comodel_name="hr.job",
        required=True,
        help="Job position this formation line is planned for. A job "
        "position can only appear once in a planning.",
    )
    quantity = fields.Integer(
        string="Target",
        default=0,
        required=True,
        help="Number of people targeted for this job position. It is "
        "filled by the user and must not be negative.",
    )
    calculation_method = fields.Selection(
        string="Calculation Method",
        selection=[
            ("manual", "Manual"),
        ],
        default="manual",
        required=True,
        help="How the target of this line is calculated by the Calculate "
        "button. Manual keeps the target filled in by the user; other "
        "methods are added by their own modules.",
    )
    main_employee_ids = fields.Many2many(
        string="Main Employees",
        comodel_name="hr.employee",
        relation="rel_mpp_formation_2_main_employee",
        column1="formation_id",
        column2="employee_id",
        readonly=True,
        help="Snapshot of the employees that hold this job position as "
        "their main job position. Written by the Generate Formation "
        "wizard only.",
    )
    additional_employee_ids = fields.Many2many(
        string="Additional Employees",
        comodel_name="hr.employee",
        relation="rel_mpp_formation_2_additional_employee",
        column1="formation_id",
        column2="employee_id",
        readonly=True,
        help="Snapshot of the employees that hold this job position as "
        "an additional job position. Written by the Generate Formation "
        "wizard only.",
    )
    vacancy_basis = fields.Selection(
        string="Vacancy Basis",
        selection=[
            ("main_additional", "Main + Additional"),
            ("main", "Main Only"),
        ],
        default="main_additional",
        required=True,
        help="Which filled number is subtracted from the target to get "
        "the vacant quantity: main and additional employees together, "
        "or main employees only.",
    )
    quantity_filled_main = fields.Integer(
        string="Filled (Main)",
        compute="_compute_quantity_filled_main",
        compute_sudo=True,
        store=True,
        help="Number of employees that hold this job position as their "
        "main job position.",
    )
    quantity_filled_additional = fields.Integer(
        string="Filled (Additional)",
        compute="_compute_quantity_filled_additional",
        compute_sudo=True,
        store=True,
        help="Number of employees that hold this job position as an "
        "additional job position.",
    )
    quantity_shortage = fields.Integer(
        string="Shortage (Main + Additional)",
        compute="_compute_quantity_shortage",
        compute_sudo=True,
        store=True,
        help="Target minus the main and additional employees. A "
        "negative value means more people than the target.",
    )
    quantity_shortage_main = fields.Integer(
        string="Shortage (Main Only)",
        compute="_compute_quantity_shortage_main",
        compute_sudo=True,
        store=True,
        help="Target minus the main employees. A negative value means "
        "more people than the target.",
    )
    quantity_filled = fields.Integer(
        string="Quantity Filled",
        compute="_compute_quantity_filled",
        compute_sudo=True,
        store=True,
        help="Filled number that follows the vacancy basis: main plus "
        "additional employees, or main employees only.",
    )
    quantity_vacant = fields.Integer(
        string="Quantity Vacant",
        compute="_compute_quantity_vacant",
        compute_sudo=True,
        store=True,
        help="Target minus the filled quantity. A negative value means "
        "more people than the target.",
    )
    is_vacant = fields.Boolean(
        string="Vacant",
        compute="_compute_is_vacant",
        compute_sudo=True,
        store=True,
        help="Checked automatically when the vacant quantity is " "greater than zero.",
    )
    notes = fields.Text(
        string="Notes",
        help="Free-form remarks about this formation line.",
    )

    @api.depends("main_employee_ids")
    def _compute_quantity_filled_main(self):
        """Count the main employees of the line."""
        for record in self:
            result = len(record.main_employee_ids)
            record.quantity_filled_main = result

    @api.depends("additional_employee_ids")
    def _compute_quantity_filled_additional(self):
        """Count the additional employees of the line."""
        for record in self:
            result = len(record.additional_employee_ids)
            record.quantity_filled_additional = result

    @api.depends("quantity", "quantity_filled_main", "quantity_filled_additional")
    def _compute_quantity_shortage(self):
        """Subtract the main and additional employees from the target."""
        for record in self:
            result = record.quantity - (
                record.quantity_filled_main + record.quantity_filled_additional
            )
            record.quantity_shortage = result

    @api.depends("quantity", "quantity_filled_main")
    def _compute_quantity_shortage_main(self):
        """Subtract the main employees from the target."""
        for record in self:
            result = record.quantity - record.quantity_filled_main
            record.quantity_shortage_main = result

    @api.depends(
        "vacancy_basis",
        "quantity_filled_main",
        "quantity_filled_additional",
    )
    def _compute_quantity_filled(self):
        """Pick the filled number that the vacancy basis asks for."""
        for record in self:
            result = record.quantity_filled_main
            if record.vacancy_basis == "main_additional":
                result += record.quantity_filled_additional
            record.quantity_filled = result

    @api.depends("quantity", "quantity_filled")
    def _compute_quantity_vacant(self):
        """Subtract the filled quantity from the target."""
        for record in self:
            result = record.quantity - record.quantity_filled
            record.quantity_vacant = result

    @api.depends("quantity_vacant")
    def _compute_is_vacant(self):
        """Flag the line as vacant when people are still missing."""
        for record in self:
            result = False
            if record.quantity_vacant > 0:
                result = True
            record.is_vacant = result

    @api.constrains("quantity")
    def _check_quantity(self):
        """Reject lines whose target is negative.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_quantity_condition():
                error_message = (
                    _(
                        """
Context: Create or update a manpower planning formation line
Database ID: %s
Problem: Target must not be negative
Solution: Set the target to 0 or more
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_quantity_condition(self):
        """Tell whether the target is zero or more.

        Extension point: override to change the minimum target.

        :return: True when valid; never raises
        """
        self.ensure_one()
        return self.quantity >= 0

    def _prepare_calculation_values(self):
        """Build the values the Calculate button writes on the line.

        Extension point: a method module adds its option to
        ``calculation_method`` and overrides this method, returning its
        values when ``calculation_method`` is its own code and calling
        ``super()`` otherwise.

        :return: dict of ``manpower_planning_formation`` write values,
            empty when the line must not be changed
        """
        self.ensure_one()
        return {}

    def _get_job_duplicate_criteria(self):
        """Build the domain of other lines using the same job position.

        Extension point: override to widen or narrow the duplicate scope.

        :return: search domain of the duplicate lines of this line
        """
        self.ensure_one()
        return [
            ("planning_id", "=", self.planning_id.id),
            ("job_id", "=", self.job_id.id),
            ("id", "!=", self.id),
        ]

    @api.constrains("job_id", "planning_id")
    def _check_job_unique(self):
        """Reject a second formation line of one job in a planning.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_job_unique_condition():
                error_message = (
                    _(
                        """
Context: Create or update a manpower planning formation line
Database ID: %s
Problem: The job position already has a formation line in this planning
Solution: Remove the duplicated line
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_job_unique_condition(self):
        """Tell whether the job position appears only once in the planning.

        :return: True when valid; never raises
        """
        self.ensure_one()
        criteria = self._get_job_duplicate_criteria()
        return self.search_count(criteria) == 0
