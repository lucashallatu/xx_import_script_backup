from odoo.tests import Form

from odoo.addons.sale.tests.common import SaleCommon


class TestSaleOrderOrderTypeOnchange(SaleCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.template_open = cls.env["sale.order.template"].create(
            {
                "name": "Template Open",
                "xx_order_type": "open",
            }
        )
        cls.template_closed = cls.env["sale.order.template"].create(
            {
                "name": "Template Closed",
                "xx_order_type": "closed",
            }
        )
        cls.template_none = cls.env["sale.order.template"].create(
            {
                "name": "Template No Type",
                # no xx_order_type set
            }
        )

    def _new_form(self):
        return Form(self.env["sale.order"])

    def _create_order_in_draft(self, order_type=None):
        with Form(self.env["sale.order"]) as f:
            f.partner_id = self.partner
            if order_type:
                f.xx_order_type = order_type
            return f.save()

    def test_001_onchange_sets_type_from_template(self):
        # Setting a template with a type should copy it to the order
        with self._new_form() as f:
            f.partner_id = self.partner
            f.sale_order_template_id = self.template_open
            order = f.save()
        self.assertEqual(order.xx_order_type, "open")

    def test_002_onchange_overrides_existing_value_when_template_has_type(self):
        # Existing order type should be overridden if the template has a type
        with self._new_form() as f:
            f.partner_id = self.partner
            f.xx_order_type = "degree"
            f.sale_order_template_id = self.template_closed
            order = f.save()
        self.assertEqual(order.xx_order_type, "closed")

    def test_003_onchange_keeps_existing_value_when_template_has_no_type(self):
        # If the template has no type, the order type should remain unchanged
        with self._new_form() as f:
            f.partner_id = self.partner
            f.xx_order_type = "pick_choose"
            f.sale_order_template_id = self.template_none
            order = f.save()
        self.assertEqual(order.xx_order_type, "pick_choose")

    def test_004_switching_template_updates_type(self):
        # Switching from one template to another should update the type accordingly
        with self._new_form() as f:
            f.partner_id = self.partner
            f.sale_order_template_id = self.template_open
            f.sale_order_template_id = self.template_closed
            order = f.save()
        self.assertEqual(order.xx_order_type, "closed")

    def test_005_xx_order_type_editable_in_draft(self):
        # In draft, the field should be editable
        order = self._create_order_in_draft()
        with Form(order) as f:
            f.xx_order_type = "degree"
            updated = f.save()
        self.assertEqual(updated.xx_order_type, "degree")

    def test_006_xx_order_type_readonly_in_sale(self):
        # After confirmation (state = 'sale'), the field should be readonly in the form
        order = self._create_order_in_draft(order_type="open")
        order.action_confirm()
        with self.assertRaises(AssertionError):
            with Form(order) as f:
                f.xx_order_type = "closed"

        # Ensure value remains unchanged
        self.assertEqual(order.xx_order_type, "open")

    def test_007_xx_order_type_readonly_in_cancel(self):
        # After cancellation (state = 'cancel'), the field should be readonly in the form
        order = self._create_order_in_draft(order_type="pick_choose")
        order.action_cancel()
        with self.assertRaises(AssertionError):
            with Form(order) as f:
                f.xx_order_type = "open"

        # Ensure value remains unchanged
        self.assertEqual(order.xx_order_type, "pick_choose")
