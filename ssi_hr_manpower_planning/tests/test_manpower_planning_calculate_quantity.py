# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import tagged

from odoo.addons.odoo_yaml_test import YamlTransactionCase


@tagged("post_install", "-at_install")
class TestManpowerPlanningCalculateQuantity(YamlTransactionCase):
    """Scenario tests for the formation target calculation."""

    def test_manpower_planning_calculate_quantity(self):
        """Run the Calculate button and default method scenarios."""
        self.run_yaml_scenario("test_data_manpower_planning_calculate_quantity.yaml")
