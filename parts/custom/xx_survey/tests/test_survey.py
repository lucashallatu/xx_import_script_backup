import base64

from odoo.fields import Command
from odoo.modules.module import get_module_resource

from odoo.addons.survey.tests import common


class TestSurvey(common.SurveyCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        User = cls.env["res.users"].with_context(no_reset_password=True)
        (group_survey_user, group_employee) = (
            cls.env.ref("survey.group_survey_user").id,
            cls.env.ref("base.group_user").id,
        )
        cls.survey_manager = User.create(
            {
                "name": "Demo User",
                "login": "demosurvey",
                "email": "demosurvey@example.com",
                "groups_id": [
                    Command.set(
                        [
                            cls.env.ref("survey.group_survey_manager").id,
                            group_survey_user,
                            group_employee,
                        ]
                    )
                ],
            }
        )
        cls.survey1 = (
            cls.env["survey.survey"]
            .with_user(cls.survey_manager)
            .create({"title": "S0", "page_ids": [Command.create({"title": "P0"})]})
        )
        cls.page1 = (
            cls.env["survey.question"]
            .with_user(cls.survey_manager)
            .create(
                {
                    "title": "First page",
                    "survey_id": cls.survey1.id,
                    "sequence": 1,
                    "is_page": True,
                }
            )
        )
        cls.user_input1 = (
            cls.env["survey.user_input"]
            .with_user(cls.survey_manager)
            .create(
                {
                    "survey_id": cls.survey1.id,
                    "partner_id": cls.survey_manager.partner_id.id,
                }
            )
        )
        # Create allowed file type records for Many2many field 'xx_allowed_filemimetypes'
        cls.filetype_pdf = cls.env["xx.survey.question.binary.type"].create(
            {"name": "application/pdf", "binary_type": "application/pdf"}
        )
        cls.filetype_png = cls.env["xx.survey.question.binary.type"].create(
            {"name": "image/png", "binary_type": "image/png"}
        )
        cls.question_binary = (
            cls.env["survey.question"]
            .with_user(cls.survey_manager)
            .create(
                {
                    "title": "Test Binary",
                    "page_id": cls.page1.id,
                    "question_type": "binary",
                    "xx_allowed_filemimetypes": [Command.set([cls.filetype_pdf.id])],
                    "xx_max_filesize": 1,
                    "constr_mandatory": True,
                    "validation_required": True,
                }
            )
        )
        cls.question_multi_binary = (
            cls.env["survey.question"]
            .with_user(cls.survey_manager)
            .create(
                {
                    "title": "Test Binary",
                    "page_id": cls.page1.id,
                    "question_type": "multi_binary",
                    "xx_allowed_filemimetypes": [Command.set([cls.filetype_png.id])],
                    "xx_max_filesize": 2,
                    "validation_required": True,
                }
            )
        )
        module_icon = get_module_resource("xx_survey", "static", "description", "icon.png")
        with open(module_icon, "rb") as img:
            cls.image_base64 = base64.b64encode(img.read())
        module_readme = get_module_resource("xx_survey", "README.rst")
        with open(module_readme, "rb") as file:
            cls.rst = base64.b64encode(file.read())

    def test_001_question_binary_with_error_values(self):
        self.assertEqual(
            self.question_binary.validate_question({}),
            {self.question_binary.id: self.question_binary.constr_error_msg},
        )
        self.assertEqual(
            self.question_binary.validate_question({"data": b""}),
            {self.question_binary.id: self.question_binary.constr_error_msg},
        )
        self.assertEqual(
            self.question_binary.validate_question({"data": "This is not a file"}),
            {self.question_binary.id: "This is not a file"},
        )
        self.question_binary.xx_max_filesize = 2
        message = "Only files with extension(s) {} are allowed."
        self.assertEqual(
            self.question_binary.validate_question({"data": self.image_base64}),
            {self.question_binary.id: message.format("application/pdf")},
        )

    def test_002_question_binary_with_valid_values(self):
        self.question_binary.write(
            {
                "xx_max_filesize": 2,
                "xx_allowed_filemimetypes": [Command.set([self.filetype_png.id])],
            }
        )
        self.assertEqual(
            self.question_binary.validate_question({"data": self.image_base64}),
            {},
        )
        self.user_input1._save_lines(
            question=self.question_binary,
            answer={
                "data": self.image_base64,
                "filename": "test image.png",
            },
        )
        self.assertTrue(
            self.user_input1.user_input_line_ids.filtered(
                lambda r: r.question_id == self.question_binary
            ).xx_answer_binary_ids,
        )

    def test_003_question_multi_binary_with_valid_values(self):
        self.assertEqual(
            self.question_multi_binary.validate_question(
                [
                    {"data": self.image_base64},
                    {"data": self.image_base64},
                    {"data": self.image_base64},
                    {"data": self.image_base64},
                ]
            ),
            {},
        )

    def test_004_question_binary_data(self):
        self.user_input1._save_lines(
            question=self.question_multi_binary,
            answer=[
                {
                    "data": self.image_base64,
                    "filename": "test image.png",
                }
            ],
        )
        answer = self.user_input1.user_input_line_ids.filtered(
            lambda r: r.question_id == self.question_multi_binary
        ).xx_answer_binary_ids
        self.assertTrue(
            answer.is_binary_image,
        )
        self.assertEqual(answer.value_binary_type, "image/png")
        self.assertEqual(answer.value_binary_size, 17825)
