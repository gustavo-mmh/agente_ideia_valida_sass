# Testes para caption_agent

import os
import unittest
from unittest.mock import patch
from agents.idea_agent import generate_idea


class TestIdeaAgent(unittest.TestCase):

    @patch.dict(os.environ, {"GEMINI_API_KEY": "mock_api_key"})
    @patch("agents.idea_agent.genai.GenerativeModel")
    def test_generate_idea(self, mock_model):
        mock_model.return_value.generate_content.return_value.text = "mock_idea"
        prompt = "roupa infantil"
        expected_idea = "mock_idea"

        result = generate_idea(prompt)

        self.assertEqual(result, expected_idea)
        mock_model.assert_called_once_with("gemini-1.5-flash")
        mock_model.return_value.generate_content.assert_called_once_with(f"Crie uma ideia de micro SaaS: {prompt}")


if __name__ == "__main__":
    unittest.main()