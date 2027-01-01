# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase: HttpCase has no cls.env in 14.0.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiManpowerPlanningRatio(HttpSavepointCase):
    """Tour tests for the ``manpower_planning`` ratio work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create a draft planning that has one line of the Ratio method."""
        super().setUpClass()
        admin = cls.env.ref("base.user_admin")
        department = cls.env["hr.department"].create(
            {"name": "Tour MPPR Calculate Dept"}
        )
        job = cls.env["hr.job"].create({"name": "Tour MPPR Calculate Job"})
        cls.env["hr.employee"].create(
            {
                "name": "Tour MPPR Calculate Employee",
                "department_id": department.id,
            }
        )
        cls.env["manpower_planning"].with_user(admin).create(
            {
                "department_id": department.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
                "user_id": admin.id,
                "formation_ids": [
                    (
                        0,
                        0,
                        {
                            "job_id": job.id,
                            "calculation_method": "ratio",
                            "ratio": 1,
                            "ratio_scope": "department",
                        },
                    ),
                ],
            }
        )

    def test_create(self):
        """Run the create tour of the formation ratio columns.

        IK: docs/manpower_planning/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_manpower_planning_ratio_manpower_planning_create",
            login="admin",
        )

    def test_calculate_quantity(self):
        """Run the calculate tour on a line of the Ratio method.

        IK: docs/manpower_planning/18-calculate-quantity.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_manpower_planning_ratio_manpower_planning_calculate_quantity",
            login="admin",
        )
