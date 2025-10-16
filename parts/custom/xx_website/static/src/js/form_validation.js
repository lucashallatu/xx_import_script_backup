odoo.define("xx_website.form_validation", [], function () {
    "use strict";

    $(document).ready(function () {
        const formSelector = "form";
        const submitSelector = "button[type=submit], input[type=submit]";
        const phoneSelector = ".s_website_form_custom[data-type=tel] input[type=tel]";
        const emailSelector =
            ".s_website_form_field[data-type=email] input[type=email]";

        $(submitSelector).on("click", function (e) {
            const form = $(this).closest(formSelector);
            if (!form.length) {
                return;
            }

            form.find("#s_website_form_result").remove();

            let valid = true;

            // Phone validation
            form.find(phoneSelector).each(function () {
                const phoneVal = $(this).val().trim();
                const phoneRegex =
                    /^\+?(\d{1,3})?[-.\s]?(\(?\d{3}\)?[-.\s]?)?(\d[-.\s]?){6,9}\d$/;
                if (!phoneRegex.test(phoneVal)) {
                    const submitDiv = form.find(".s_website_form_submit").first();
                    submitDiv.find("#s_website_form_result").remove();
                    $("<span>", {
                        id: "s_website_form_result",
                        class: "me-2 small text-danger",
                        html:
                            '<i class="fa fa-close me-1" role="img" aria-hidden="true" title="Error"></i>Invalid phone number: ' +
                            phoneVal,
                    }).insertBefore(submitDiv.find("button[type=submit]").first());
                    $(this).focus();
                    valid = false;
                    return false;
                }
            });
            if (!valid) {
                e.preventDefault();
                e.stopPropagation();
                return;
            }

            // Email validation - Execute only if element is visible and exists
            const emails = form.find(emailSelector).filter(function () {
                return $(this).is(":visible");
            });
            emails.each(function () {
                const $input = $(this);
                const $container = $input.closest(".s_website_form_custom");
                const emailVal = $input.val().trim();

                const emailRegex = /^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,}$/;

                if (!emailRegex.test(emailVal)) {
                    const submitDiv = form.find(".s_website_form_submit").first();
                    if (submitDiv.length) {
                        submitDiv.find("#s_website_form_result").remove();
                        $("<span>", {
                            id: "s_website_form_result",
                            class: "me-2 small text-danger",
                            html:
                                '<i class="fa fa-close me-1" role="img" aria-hidden="true" title="Error"></i>Invalid email address: ' +
                                emailVal,
                        }).insertBefore(submitDiv.find("button[type=submit]").first());
                    }
                    $container.addClass("o_has_error");
                    $input.addClass("is-invalid");
                    $input.focus();
                    valid = false;
                    return false;
                }
                $container.removeClass("o_has_error");
                $input.removeClass("is-invalid");
            });

            if (!valid) {
                e.preventDefault();
                e.stopPropagation();
            }
        });
    });
});
