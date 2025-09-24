import {BooleanField} from "@web/views/fields/boolean/boolean_field";
import {DocumentsDetailsPanel} from "@documents/components/documents_details_panel/documents_details_panel";
import {patch} from "@web/core/utils/patch";

patch(DocumentsDetailsPanel, {
    components: {
        ...DocumentsDetailsPanel.components,
        BooleanField,
    },
});
