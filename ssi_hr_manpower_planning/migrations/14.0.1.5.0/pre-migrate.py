# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.1.4.1 -> 14.0.1.5.0
#
# Changes: a formation line is now one line per job position, and the
#          employees are written as snapshots by the Generate Formation
#          wizard. The single ``employee_id`` field of the line is
#          removed, so its column would be left behind as an orphan.
#          The column is renamed to a legacy name instead, which keeps
#          the old data for reference. The old lines are not converted
#          to the new shape: their target stays and their filled
#          numbers start at zero.

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)

TABLE = "manpower_planning_formation"
COLUMN = "employee_id"


@openupgrade.migrate()
def migrate(env, version):
    """Rename the removed employee column of the formation to a legacy one.

    A table or a column that does not exist, or a legacy column that
    already exists, is skipped, so a second run changes nothing.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; renames a column of the formation table
    """
    cr = env.cr
    legacy = openupgrade.get_legacy_name(COLUMN)
    if (
        openupgrade.table_exists(cr, TABLE)
        and openupgrade.column_exists(cr, TABLE, COLUMN)
        and not openupgrade.column_exists(cr, TABLE, legacy)
    ):
        openupgrade.rename_columns(cr, {TABLE: [(COLUMN, legacy)]})
        _logger.info("Renamed %s.%s to %s.", TABLE, COLUMN, legacy)
