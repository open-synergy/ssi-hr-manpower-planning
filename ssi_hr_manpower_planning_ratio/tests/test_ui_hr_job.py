# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase: HttpCase has no cls.env in 14.0.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiHrJobRatio(HttpSavepointCase):
    """Tour tests for the ``hr.job`` ratio work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the job position edited by the tour."""
        super().setUpClass()
        driver_job = cls.env["hr.job"].create({"name": "Tour MPPR Driver Job"})
        cls.env["hr.job"].create(
            {
                "name": "Tour MPPR Edit Job",
                "manpower_ratio": 10,
                "manpower_ratio_scope": "job",
                "manpower_ratio_job_ids": [(6, 0, driver_job.ids)],
            }
        )

    def test_edit(self):
        """Run the edit tour of the ``hr.job`` ratio fields.

        IK: docs/hr_job/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_manpower_planning_ratio_hr_job_edit",
            login="admin",
        )
