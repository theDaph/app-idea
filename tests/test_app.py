import unittest

import app


class EngineTests(unittest.TestCase):
    def test_illustration_contains_required_sections(self):
        out = app.generate_illustration_prompt(
            character="oley",
            pose="sitting with one paw lifted",
            emotion="calm but curious",
            environment="sunny reading corner",
            props="storybook and blanket",
            interaction="looking toward Suki",
        )
        self.assertIn("STYLE BLOCK", out)
        self.assertIn("CHARACTER BLOCK", out)
        self.assertIn("SCENE BLOCK", out)
        self.assertIn("RENDER BLOCK", out)
        self.assertIn("QC CHECKLIST", out)
        self.assertIn("VERIFICATION CRITERIA", out)

    def test_image_edit_preserves_required_constraints(self):
        out = app.generate_image_edit_prompt(
            character="suki",
            pose="standing profile",
            camera_angle="eye level",
            prop_placement="ball to left paw",
            ground_shadow="oval under body",
            background_layout="living room wall and rug",
        )
        self.assertIn("Delete original animal anatomy completely", out)
        self.assertIn("Preserve background exactly", out)
        self.assertIn("Character: Suki", out)

    def test_story_returns_20_pages(self):
        out = app.generate_story_text(
            title="I Can Wait",
            situation="I want my turn with the paintbrush.",
            trigger="Oley gets the brush first.",
            body_sensation="My tummy feels twisty.",
            coping_attempt="I put my paws on my belly and breathe.",
        )
        self.assertIn("Page 20:", out)
        self.assertIn("Target age: 3–6", out)


if __name__ == "__main__":
    unittest.main()
