import unittest
from EmotionDetection import emotion_detector


class TestEmotionDetection(unittest.TestCase):

    def test_emotion_detector_valid(self):
        """Test normal text input"""
        result = emotion_detector("I am happy today")
        self.assertIsNotNone(result)
        self.assertIn("joy", result)
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_emotion_detector_blank(self):
        """Test blank input returns None"""
        result = emotion_detector("")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()