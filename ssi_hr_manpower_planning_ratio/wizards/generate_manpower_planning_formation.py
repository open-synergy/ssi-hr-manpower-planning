# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


# Extension of the Generate Formation wizard: job positions that have a
# manpower ratio get new lines of the Ratio method with their settings.
class GenerateManpowerPlanningFormation(models.TransientModel):
    _name = "generate_manpower_planning_formation"
    _inherit = [
        "generate_manpower_planning_formation",
    ]

    def _get_formation_calculation_method(self, job):
        """Pick the Ratio method for job positions that have a ratio.

        :param job: a single ``hr.job`` record
        :return: ``"ratio"`` when the manpower ratio is greater than
            zero, otherwise the value of ``super()``
        """
        self.ensure_one()
        if job.manpower_ratio > 0:
            return "ratio"
        return super()._get_formation_calculation_method(job)

    def _prepare_formation_values(self, job, main_ids, additional_ids):
        """Add the ratio settings of the job position to a Ratio line.

        :param job: a single ``hr.job`` record
        :param main_ids: ids of the employees holding the job as main job
        :param additional_ids: ids of the employees holding the job as
            additional job
        :return: ``manpower_planning_formation`` create values
        """
        self.ensure_one()
        values = super()._prepare_formation_values(job, main_ids, additional_ids)
        if values.get("calculation_method") == "ratio":
            values.update(
                {
                    "ratio": job.manpower_ratio,
                    "ratio_scope": job.manpower_ratio_scope,
                    "ratio_job_ids": [(6, 0, job.manpower_ratio_job_ids.ids)],
                }
            )
        return values
