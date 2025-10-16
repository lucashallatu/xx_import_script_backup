from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class EditionsTestCase(TransactionCase):
    def setUp(self):
        super().setUp()
        # Create test editions
        self.edition1 = self.env["xx.edition"].create(
            {
                "name": "Edition 1",
                "program_type": "ftm",
                "sequence": 10,
            }
        )

        self.edition2 = self.env["xx.edition"].create(
            {
                "name": "Edition 2",
                "program_type": "exm",
                "sequence": 15,
            }
        )

    def test_001_compute_display_name(self):
        # Create parent-child relationship
        child_edition = self.env["xx.edition"].create(
            {
                "name": "Child Edition",
                "parent_id": self.edition1.id,
            }
        )
        child_edition._compute_display_name()
        self.assertEqual(child_edition.display_name, "Edition 1 / Child Edition")

    def test_002_check_parent_id_max_depth(self):
        # Create two-level hierarchy
        child_edition = self.env["xx.edition"].create(
            {
                "name": "Child Edition",
                "parent_id": self.edition1.id,
            }
        )

        # Try to add third level
        grandchild_edition = self.env["xx.edition"].new(
            {
                "name": "Grandchild Edition",
                "parent_id": child_edition.id,
            }
        )

        with self.assertRaises(ValueError):
            grandchild_edition.check_parent_id()

    def test_003_onchange_parent_id(self):
        child_edition = self.env["xx.edition"].new(
            {
                "name": "Child Edition",
                "program_type": "other",
            }
        )

        # Set parent and trigger onchange
        child_edition.parent_id = self.edition1
        child_edition._onchange_parent_id()
        self.assertEqual(child_edition.program_type, "ftm")

    def test_004_write_program_type_propagation(self):
        child_edition = self.env["xx.edition"].create(
            {
                "name": "Child Edition",
                "parent_id": self.edition1.id,
                "program_type": "ftm",
            }
        )

        # Change parent program_type
        self.edition1.write({"program_type": "emba"})
        self.assertEqual(child_edition.program_type, "emba")

        # Test with no children
        self.edition2.write({"program_type": "ephd"})  # Should not raise error
