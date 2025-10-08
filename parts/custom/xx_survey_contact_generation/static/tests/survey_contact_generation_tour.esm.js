/* @odoo-module */
import {registry} from "@web/core/registry";

registry.category("web_tour.tours").add("test_survey_contact_generation", {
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
            content: "Email",
            trigger: ".js_question-wrapper input.o_survey_question_text_box",
            run: "edit myname@test.com",
        },
        {
            content: "Submit and go to Next Page",
            trigger: 'button[type="submit"]',
            run: "click",
        },
        {
            content: "Notes",
            trigger: ".js_question-wrapper textarea.o_survey_question_text_box",
            run: "edit This is a test note",
        },
        {
            content: "Submit and go to Next Page",
            trigger: 'button[type="submit"]',
            run: "click",
        },
        {
            content: "Color",
            trigger: ".js_question-wrapper input.o_survey_question_numerical_box",
            run: "edit 123",
        },
        {
            content: "Submit and go to Next Page",
            trigger: 'button[type="submit"]',
            run: "click",
        },
        {
            content: "Country",
            trigger:
                ".js_question-wrapper label:contains('Belgium') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Tags",
            trigger:
                ".js_question-wrapper label:contains('Prospects') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Tags",
            trigger:
                ".js_question-wrapper label:contains('Vendor') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Click Submit and go to Next Page",
            trigger: "button[type='submit']",
            run: "click",
        },
        {
            content: "Function",
            trigger:
                ".js_question-wrapper label:contains('Technical consultant') input.o_survey_form_choice_item:not(:visible)",
            run: "click",
        },
        {
            content: "Function",
            trigger:
                ".js_question-wrapper label:contains('Services') input.o_survey_form_choice_item:not(:visible)",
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
