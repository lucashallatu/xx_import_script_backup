/* @odoo-module */

import {_t} from "@web/core/l10n/translation";
import publicWidget from "@web/legacy/js/public/public_widget";
import {rpc} from "@web/core/network/rpc";

publicWidget.registry.AdmissionApply = publicWidget.Widget.extend({
    selector: "#admission_apply",
    events: {
        "click #admission_apply_button": "_onApplyClick",
    },

    _onApplyClick: function (ev) {
        ev.preventDefault();

        const $applyButton = this.$el.find("#admission_apply_button");
        const $applyAlert = this.$el.find("#admission_apply_alert");
        const $applyLoading = $applyButton.find("#admission_apply_loading");
        const $applyNow = $applyButton.find("#admission_apply_now");
        const projectId = $applyButton.data("project_id");

        // Show loading state
        $applyAlert.addClass("d-none");
        $applyButton.prop("disabled", true);
        const originalText = $applyNow.text();
        $applyNow.text(_t("Applying..."));
        $applyLoading.removeClass("d-none");

        // Make RPC call
        rpc("/my/applications/apply", {
            project_id: projectId,
        })
            .then((result) => {
                if (result && result.error) {
                    $applyAlert.removeClass("d-none");
                    $applyAlert.text(result.error);

                    // Restore button state
                    $applyButton.prop("disabled", false);
                    $applyNow.text(originalText);
                    $applyLoading.addClass("d-none");
                } else {
                    window.location.reload();
                }
            })
            .catch((error) => {
                // Handle error
                console.error("Error applying:", error);
                $applyAlert.removeClass("d-none");
                $applyAlert.text(
                    _t(
                        "An error occurred while processing your application. Please try again."
                    )
                );

                // Restore button state
                $applyButton.prop("disabled", false);
                $applyNow.text(originalText);
                $applyLoading.addClass("d-none");
            });
    },
});
