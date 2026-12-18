# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestManpowerPlanningGenerateFormation(YamlTransactionCase):
    """Cover the Generate Formation wizard and the formation numbers."""

    def test_generate_formation(self):
        """Run the generate formation scenarios."""
        self.run_yaml_scenario("test_data_manpower_planning_generate_formation.yaml")

    def test_action_generate_formation(self):
        """Assert the button action returns the wizard window action.

        Pure Python — trigger P1 (L-01: ``call`` discards the method
        return value, so the returned action dict can't be asserted
        from YAML).
        """
        department = self.env["hr.department"].create({"name": "MPP GF Action Dept"})
        planning = self.env["manpower_planning"].create(
            {
                "department_id": department.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
            }
        )
        action = planning.action_generate_formation()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "generate_manpower_planning_formation")
        self.assertEqual(action["target"], "new")
        self.assertEqual(action["context"]["default_planning_id"], planning.id)
