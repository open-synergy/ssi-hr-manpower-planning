# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.1.4.1 -> 14.0.1.5.0
#
# Changes: the filled and vacant numbers of a formation line no longer
#          come from an employee but from the employee snapshots and
#          the vacancy basis. The stored computes that already existed
#          (``quantity_filled`` and ``is_vacant`` of the line,
#          ``quantity_filled`` and ``quantity_vacant`` of the planning)
#          are not recomputed by Odoo, because their columns already
#          exist. Old lines have no snapshot, so they are filled with
#          zero and vacant for their whole target.

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)


@openupgrade.migrate()
def migrate(env, version):
    """Recompute the stored filled and vacant numbers of the formation.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; recomputes stored fields of the formation lines
        and of the plannings
    """
    formations = env["manpower_planning_formation"].search([])
    for name in ("quantity_filled", "quantity_vacant", "is_vacant"):
        env.add_to_compute(formations._fields[name], formations)
    formations.flush(["quantity_filled", "quantity_vacant", "is_vacant"])
    _logger.info("Recomputed %s formation line(s).", len(formations))
    plannings = env["manpower_planning"].search([])
    for name in ("quantity_filled", "quantity_vacant"):
        env.add_to_compute(plannings._fields[name], plannings)
    plannings.flush(["quantity_filled", "quantity_vacant"])
    _logger.info("Recomputed %s manpower planning(s).", len(plannings))
