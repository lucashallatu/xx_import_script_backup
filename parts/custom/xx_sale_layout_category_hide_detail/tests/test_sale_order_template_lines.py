from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestSaleOrderTemplateLines(TransactionCase):
    def setUp(self):
        super().setUp()

        self.partner_portal = self.env.ref("base.partner_demo_portal")

        self.product_storage_box = self.env.ref("product.product_product_7")
        self.product_large_cabinet = self.env.ref("product.product_product_6")
        self.product_pedal_bin = self.env.ref("product.product_product_9")
        self.product_cabinet_with_doors = self.env.ref("product.product_product_10")
        self.product_large_desk = self.env.ref("product.product_product_8")

        self.sale_order_template = self.env["sale.order.template"].create(
            {
                "name": "Test SOT",
            }
        )

        sale_order_template_lines = [
            (0, 0, {"display_type": False, "product_id": self.product_storage_box.id}),
            (0, 0, {"display_type": "line_section", "name": "Test Section 1"}),
            (
                0,
                0,
                {
                    "display_type": False,
                    "product_id": self.product_large_cabinet.id,
                    "xx_show_details": False,
                    "xx_show_section_subtotal": True,
                    "xx_show_subtotal": True,
                    "xx_show_line_amount": True,
                },
            ),
            (0, 0, {"display_type": "line_section", "name": "Test Section 2"}),
            (
                0,
                0,
                {
                    "display_type": False,
                    "product_id": self.product_pedal_bin.id,
                    "xx_show_details": False,
                    "xx_show_section_subtotal": False,
                    "xx_show_subtotal": True,
                    "xx_show_line_amount": True,
                },
            ),
            (0, 0, {"display_type": "line_section", "name": "Test Section 3"}),
            (
                0,
                0,
                {
                    "display_type": False,
                    "product_id": self.product_cabinet_with_doors.id,
                    "xx_show_details": True,
                    "xx_show_section_subtotal": True,
                    "xx_show_subtotal": False,
                    "xx_show_line_amount": True,
                },
            ),
            (0, 0, {"display_type": "line_section", "name": "Test Section 4"}),
            (
                0,
                0,
                {
                    "display_type": False,
                    "product_id": self.product_large_desk.id,
                    "xx_show_details": True,
                    "xx_show_section_subtotal": True,
                    "xx_show_subtotal": True,
                    "xx_show_line_amount": False,
                },
            ),
        ]

        self.sale_order_template.write({"sale_order_template_line_ids": sale_order_template_lines})

    def test_001_create_sale_order_from_template(self):
        sale_order = self.env["sale.order"].create(
            {
                "partner_id": self.partner_portal.id,
                "sale_order_template_id": self.sale_order_template.id,
            }
        )

        # trigger onchange to load template lines
        sale_order._onchange_sale_order_template_id()

        sol_product_storage_box = sale_order.order_line.filtered(
            lambda x: x.product_id == self.product_storage_box
        )
        self.assertTrue(sol_product_storage_box.show_details)
        self.assertTrue(sol_product_storage_box.show_section_subtotal)
        self.assertTrue(sol_product_storage_box.show_subtotal)
        self.assertTrue(sol_product_storage_box.show_line_amount)

        sol_product_large_cabinet = sale_order.order_line.filtered(
            lambda x: x.product_id == self.product_large_cabinet
        )
        self.assertFalse(sol_product_large_cabinet.show_details)
        self.assertTrue(sol_product_large_cabinet.show_section_subtotal)
        self.assertTrue(sol_product_large_cabinet.show_subtotal)
        self.assertTrue(sol_product_large_cabinet.show_line_amount)

        sol_product_pedal_bin = sale_order.order_line.filtered(
            lambda x: x.product_id == self.product_pedal_bin
        )
        self.assertFalse(sol_product_pedal_bin.show_details)
        self.assertFalse(sol_product_pedal_bin.show_section_subtotal)
        self.assertTrue(sol_product_pedal_bin.show_subtotal)
        self.assertTrue(sol_product_pedal_bin.show_line_amount)

        sol_product_cabinet_with_doors = sale_order.order_line.filtered(
            lambda x: x.product_id == self.product_cabinet_with_doors
        )
        self.assertTrue(sol_product_cabinet_with_doors.show_details)
        self.assertTrue(sol_product_cabinet_with_doors.show_section_subtotal)
        self.assertFalse(sol_product_cabinet_with_doors.show_subtotal)
        self.assertTrue(sol_product_cabinet_with_doors.show_line_amount)

        sol_product_large_desk = sale_order.order_line.filtered(
            lambda x: x.product_id == self.product_large_desk
        )
        self.assertTrue(sol_product_large_desk.show_details)
        self.assertTrue(sol_product_large_desk.show_section_subtotal)
        self.assertTrue(sol_product_large_desk.show_subtotal)
        self.assertFalse(sol_product_large_desk.show_line_amount)
