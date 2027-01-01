# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import tagged

from odoo.addons.odoo_yaml_test import YamlTransactionCase


@tagged("post_install", "-at_install")
class TestManpowerPlanningRatio(YamlTransactionCase):
    """Tests for the Ratio calculation method."""

    def test_manpower_planning_ratio(self):
        """Run the Ratio calculation, wizard default and constraint scenarios."""
        self.run_yaml_scenario("test_data_manpower_planning_ratio.yaml")

    def test_ratio_company_scope_rounds_up(self):
        """Calculate 280 company employees at ratio 100 into a target of 3.

        Pure Python, trigger P10 (limitations L-09, L-10): the 280 employees are
        built in a loop, which a YAML scenario cannot express.
        """
        company = self.env["res.company"].create({"name": "MPPR P10 Company"})
        env = self.env(context=dict(self.env.context, tracking_disable=True))
        employee_obj = env["hr.employee"].with_company(company)
        # hr.employee create is not batch capable in 14.0.
        for number in range(280):
            employee_obj.create(
                {"name": "MPPR P10 Employee %s" % number, "company_id": company.id}
            )
        department = env["hr.department"].create(
            {"name": "MPPR P10 Department", "company_id": company.id}
        )
        job = env["hr.job"].create({"name": "MPPR P10 Job", "company_id": company.id})
        planning = env["manpower_planning"].create(
            {
                "company_id": company.id,
                "department_id": department.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
            }
        )
        line = env["manpower_planning_formation"].create(
            {
                "planning_id": planning.id,
                "job_id": job.id,
                "calculation_method": "ratio",
                "ratio": 100,
                "ratio_scope": "company",
            }
        )

        planning.action_calculate_quantity()

        self.assertEqual(line.ratio_driver_quantity, 280)
        self.assertEqual(line.quantity, 3)
