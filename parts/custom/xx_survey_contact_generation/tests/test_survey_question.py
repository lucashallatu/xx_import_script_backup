from odoo.tests import Form, TransactionCase, tagged


@tagged("post_install", "-at_install")
class SurveyQuestionTestCase(TransactionCase):
    def setUp(self):
        super().setUp()
        self.survey_question_name = self.env["survey.question"].create(
            {
                "title": "Name",
                "question_type": "char_box",
            }
        )
        self.survey_question_country = self.env["survey.question"].create(
            {
                "title": "Country",
                "question_type": "simple_choice",
            }
        )

        self.char_field_name = self.env.ref("base.field_res_partner__name")
        self.many2one_field_country_id = self.env.ref("base.field_res_partner__country_id")

        # Create a test user to be found in the relation search
        self.test_user = self.env["res.users"].create(
            {
                "name": "Test User",
                "login": "test_user_for_survey_answer",
            }
        )

    def test_001_compute_xx_allowed_field_domain(self):
        # Define test cases with question types and expected allowed types
        test_cases = [
            ("char_box", ["char", "html"]),
            ("text_box", ["char"]),
            ("numerical_box", ["integer", "float", "html", "char"]),
            ("date", ["date", "char"]),
            ("datetime", ["datetime", "html", "char"]),
            ("simple_choice", ["many2one", "html", "char"]),
            ("multiple_choice", ["many2many", "html", "char"]),
        ]

        for question_type, expected_types in test_cases:
            # Set question type
            self.survey_question_name.question_type = question_type

            # Trigger computation
            self.survey_question_name._compute_xx_allowed_field_domain()

            # Build expected domain
            expected_domain = [
                ("model", "=", "res.partner"),
                ("ttype", "in", expected_types),
                ("store", "=", True),
                ("readonly", "=", False),
            ]

            # Assert domain is correctly computed
            self.assertEqual(self.survey_question_name.xx_allowed_field_domain, expected_domain)

    def test_002_onchange_question_type(self):
        self.survey_question_name.xx_res_partner_field_id = self.char_field_name.id

        # Verify initial state - field should be set
        self.assertEqual(
            self.survey_question_name.xx_res_partner_field_id.id,
            self.char_field_name.id,
        )

        # Trigger the onchange by changing question type
        self.survey_question_name.question_type = "text_box"
        self.survey_question_name._onchange_question_type()

        # Assert that the contact field is cleared
        self.assertFalse(self.survey_question_name.xx_res_partner_field_id)

    def test_003_default_get(self):
        with Form(self.survey_question_name) as question_form_name:
            question_form_name.xx_res_partner_field_id = self.char_field_name
            question_form_name.constr_mandatory = True

        with Form(self.survey_question_country) as question_form_country:
            question_form_country.xx_res_partner_field_id = self.many2one_field_country_id
            question_form_country.constr_mandatory = True
            # Create Belgium answer using Form's O2M proxy
            with question_form_country.suggested_answer_ids.new() as answer_line:
                answer_line.value = "Belgium"
                answer_line.xx_res_partner_field_resource_ref = self.env.ref("base.be")

            # Create Netherlands answer using Form's O2M proxy
            with question_form_country.suggested_answer_ids.new() as answer_line:
                answer_line.value = "Netherlands"
                answer_line.xx_res_partner_field_resource_ref = self.env.ref("base.nl")

        # Verify the default_get behavior
        saved_country_question = question_form_country.save()
        self.assertEqual(len(saved_country_question.suggested_answer_ids), 2)
