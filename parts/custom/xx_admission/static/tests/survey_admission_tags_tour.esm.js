/* @odoo-module */
import {registry} from "@web/core/registry";

registry.category("web_tour.tours").add("test_survey_admission_tags", {
    test: true,
    steps: () => [
        {
            content: "Click on Start",
            trigger: ".o_survey_start button[type='submit']",
            run: "click",
        },
        {
            content: "Name",
            trigger: ".js_question-wrapper input.o_survey_question_text_box",
            run: "edit My Name",
        },
        {
            content: "Submit and go to Next Page",
            trigger: 'button[type="submit"]',
            run: "click",
        },
        {
            content: "Admission Tag",
            trigger:
                ".js_question-wrapper label:contains('AT 3') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Submit and go to Next Page",
            trigger: 'button[type="submit"]',
            run: "click",
        },
        {
            content: "Admission Tags",
            trigger:
                ".js_question-wrapper label:contains('AT 1') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Admission Tags",
            trigger:
                ".js_question-wrapper label:contains('AT 2') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Click Submit",
            trigger: "button[type='submit']",
            run: "click",
        },
        {
            content: "Thank you",
            trigger: "h1:contains('Thank you!')",
        },
    ],
});
