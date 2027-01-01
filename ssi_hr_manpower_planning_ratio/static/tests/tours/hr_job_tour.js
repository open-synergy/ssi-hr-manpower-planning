/* Copyright 2027 OpenSynergy Indonesia
   Copyright 2027 PT. Simetri Sinergi Indonesia
   License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl). */

odoo.define("ssi_hr_manpower_planning_ratio.hr_job_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/hr_job/02-edit.md
    // Delta-only: navigation comes from the base work instruction of ssi_hr;
    // only the additional fields are checked.
    tour.register(
        "ssi_hr_manpower_planning_ratio_hr_job_edit",
        {
            test: true,
            url: "/web",
        },
        [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Human Resource app",
                trigger: '.o_app[data-menu-xmlid="ssi_hr.menu_root_human_resource"]',
            },
            {
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr.menu_human_resource_configuration"]',
            },
            {
                content: "Open the Job Positions menu",
                trigger: '.o_menu_sections [data-menu-xmlid="ssi_hr.hr_job_menu"]',
            },
            {
                content: "Job Positions list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Job Positions)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Open the job position",
                trigger: ".o_data_row:contains(Tour MPPR Edit Job) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Click Edit",
                trigger: ".o_form_button_edit",
                extra_trigger: ".o_form_view.o_form_readonly",
            },
            {
                content: "Click the Manpower Ratio tab",
                trigger: ".o_notebook .nav-link:contains(Manpower Ratio)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            // -- Additional Fields.
            {
                content: "Manpower Ratio field is displayed",
                trigger:
                    ".o_notebook .tab-pane.active .o_field_widget[name='manpower_ratio']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Manpower Ratio Scope field is displayed",
                trigger:
                    ".o_notebook .tab-pane.active .o_field_widget[name='manpower_ratio_scope']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Manpower Ratio Job Positions field is displayed",
                trigger:
                    ".o_notebook .tab-pane.active .o_field_widget[name='manpower_ratio_job_ids']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
