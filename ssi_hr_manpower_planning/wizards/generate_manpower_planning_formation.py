# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, fields, models
from odoo.exceptions import UserError


class GenerateManpowerPlanningFormation(models.TransientModel):
    """
    Wizard that creates or refreshes the formation lines of a draft
    manpower planning. It reads the job positions instead of the
    employees, so a job position without any employee also gets a line.
    Each line stores a snapshot of the main and additional employees of
    the job position; the target is left for the user to fill.
    """

    _name = "generate_manpower_planning_formation"
    _description = "Generate Manpower Planning Formation"

    planning_id = fields.Many2one(
        string="# Manpower Planning",
        comodel_name="manpower_planning",
        required=True,
        help="Draft manpower planning whose formation is generated. It is "
        "passed by the button of the planning.",
    )
    job_ids = fields.Many2many(
        string="Job Positions",
        comodel_name="hr.job",
        relation="rel_generate_mpp_formation_2_job",
        column1="wizard_id",
        column2="job_id",
        help="Job positions to generate. Leave empty to generate all job "
        "positions of the company of the planning.",
    )
    vacancy_basis = fields.Selection(
        string="Vacancy Basis",
        selection=[
            ("main_additional", "Main + Additional"),
            ("main", "Main Only"),
        ],
        default="main_additional",
        required=True,
        help="Vacancy basis given to the new formation lines. Lines that "
        "already exist keep their own basis.",
    )

    def action_confirm(self):
        """Generate the formation lines of the planning.

        :return: an ``ir.actions.act_window_close`` dict
        """
        for record in self.sudo():
            result = record._generate_formation()
        return result

    def _generate_formation(self):
        """Create or refresh one formation line per job position.

        A job position without a line gets a new line with a target of
        zero and the vacancy basis of the wizard. A job position that
        already has a line keeps its target and vacancy basis; only its
        employee snapshots are written again.

        :raises UserError: when the planning is not a draft
        :return: an ``ir.actions.act_window_close`` dict
        """
        self.ensure_one()
        planning = self.planning_id
        if planning.state != "draft":
            error_message = (
                _(
                    """
Document Type: %s
Context: Generate formation lines
Database ID: %s
Problem: Formation lines can only be generated while the planning is draft
Solution: Restart the planning to draft first
"""
                )
                % (
                    planning._description.lower(),
                    planning.id,
                )
            )
            raise UserError(error_message)
        formation_obj = self.env["manpower_planning_formation"]
        main_map, additional_map = self._get_employee_map()
        existing = {}
        for formation in planning.formation_ids:
            existing[formation.job_id.id] = formation
        for job in self.env["hr.job"].search(self._get_job_criteria()):
            main_ids = main_map.get(job.id, [])
            additional_ids = additional_map.get(job.id, [])
            if job.id in existing:
                existing[job.id].write(
                    self._prepare_formation_update_values(main_ids, additional_ids)
                )
            else:
                formation_obj.create(
                    self._prepare_formation_values(job, main_ids, additional_ids)
                )
        return {"type": "ir.actions.act_window_close"}

    def _get_job_criteria(self):
        """Build the domain of the job positions that get a line.

        Extension point: override to add more filters.

        :return: search domain of the selected job positions, or of all
            job positions of the company of the planning when none is
            selected
        """
        self.ensure_one()
        criteria = [("company_id", "=", self.planning_id.company_id.id)]
        if self.job_ids:
            criteria.append(("id", "in", self.job_ids.ids))
        return criteria

    def _get_employee_criteria(self):
        """Build the domain of the employees that fill the job positions.

        Extension point: override to add more filters.

        :return: search domain of the active employees of the company
            of the planning, limited to the department of the planning
            and its child departments when the department is set
        """
        self.ensure_one()
        planning = self.planning_id
        criteria = [
            ("company_id", "=", planning.company_id.id),
            ("active", "=", True),
        ]
        if planning.department_id:
            criteria.append(("department_id", "child_of", planning.department_id.id))
        return criteria

    def _get_employee_map(self):
        """Group the matching employees per job position.

        :return: tuple of two dicts, the ids of the employees holding
            the job position as main job and as additional job, keyed by
            the id of the job position
        """
        self.ensure_one()
        main_map = {}
        additional_map = {}
        employees = self.env["hr.employee"].search(self._get_employee_criteria())
        for employee in employees:
            if employee.job_id:
                main_map.setdefault(employee.job_id.id, []).append(employee.id)
            for job in employee.additional_job_ids:
                additional_map.setdefault(job.id, []).append(employee.id)
        return main_map, additional_map

    def _prepare_formation_values(self, job, main_ids, additional_ids):
        """Build the create values of the line of a job position.

        Extension point: override to fill more fields of the line.

        :param job: a single ``hr.job`` record
        :param main_ids: ids of the employees holding the job as main job
        :param additional_ids: ids of the employees holding the job as
            additional job
        :return: ``manpower_planning_formation`` create values with a
            target of zero
        """
        self.ensure_one()
        values = self._prepare_formation_update_values(main_ids, additional_ids)
        values.update(
            {
                "planning_id": self.planning_id.id,
                "job_id": job.id,
                "quantity": 0,
                "vacancy_basis": self.vacancy_basis,
                "calculation_method": self._get_formation_calculation_method(job),
            }
        )
        return values

    def _get_formation_calculation_method(self, job):
        """Pick the calculation method of a new line of a job position.

        Extension point: override to give some job positions another
        method. Lines that already exist keep their own method.

        :param job: a single ``hr.job`` record
        :return: a ``calculation_method`` selection value
        """
        self.ensure_one()
        return "manual"

    def _prepare_formation_update_values(self, main_ids, additional_ids):
        """Build the values that refresh the employee snapshots.

        :param main_ids: ids of the employees holding the job as main job
        :param additional_ids: ids of the employees holding the job as
            additional job
        :return: values rewriting both employee snapshots of a line
        """
        self.ensure_one()
        return {
            "main_employee_ids": [(6, 0, main_ids)],
            "additional_employee_ids": [(6, 0, additional_ids)],
        }
