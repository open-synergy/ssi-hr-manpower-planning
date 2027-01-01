/* Copyright 2027 OpenSynergy Indonesia
   Copyright 2027 PT. Simetri Sinergi Indonesia
   License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl). */

odoo.define("ssi_hr_manpower_planning_ratio.manpower_planning_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Flow 1 of the base work instructions of ssi_hr_manpower_planning.
    function openPlanningList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Human Resource app",
                trigger: '.o_app[data-menu-xmlid="ssi_hr.menu_root_human_resource"]',
            },
            {
                content: "Open the Manpower Planning menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr_manpower_planning.manpower_planning_menu"]',
            },
            {
                content: "Open the Manpower Plannings menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr_manpower_planning.manpower_planning_menu_item"]',
            },
            {
                content: "Manpower Plannings list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Manpower Plannings)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    function assertFormationColumn(fieldName) {
        return {
            content: "Formation column " + fieldName + " is displayed",
            trigger:
                ".o_field_x2many[name='formation_ids'] th[data-name='" +
                fieldName +
                "']",
            run: function () {
                // Assertion only.
            },
        };
    }

    // IK: docs/manpower_planning/01-create.md
    // Delta-only: the additional columns of the formation lines.
    tour.register(
        "ssi_hr_manpower_planning_ratio_manpower_planning_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(openPlanningList(), [
            {
                content: "Click Create",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Formations tab",
                trigger: ".o_notebook .nav-link:contains(Formations)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            assertFormationColumn("ratio"),
            assertFormationColumn("ratio_scope"),
            assertFormationColumn("ratio_job_ids"),
            assertFormationColumn("ratio_driver_quantity"),
        ])
    );

    // IK: docs/manpower_planning/18-calculate-quantity.md
    // Retraces the base Calculate flow on a planning with a Ratio line.
    tour.register(
        "ssi_hr_manpower_planning_ratio_manpower_planning_calculate_quantity",
        {
            test: true,
            url: "/web",
        },
        [].concat(openPlanningList(), [
            {
                content: "Open the manpower planning",
                trigger:
                    ".o_data_row:contains(Tour MPPR Calculate Dept) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Calculate button",
                trigger:
                    ".o_statusbar_buttons button[name='action_calculate_quantity']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Calculate has finished",
                trigger:
                    ".o_statusbar_buttons button[name='action_calculate_quantity']:enabled",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Formations tab",
                trigger: ".o_notebook .nav-link:contains(Formations)",
            },
            {
                content: "The Ratio line is shown",
                trigger:
                    ".o_field_x2many[name='formation_ids'] .o_data_row:contains(Tour MPPR Calculate Job)",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );
});
