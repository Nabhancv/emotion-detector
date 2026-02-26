"""
Emotion Detection Module
------------------------
This module provides a function to analyze emotions in text
using the Watson NLP Emotion API.
"""

import requests


def emotion_detector(text_to_analyze):
    """
    Analyze text and return emotion scores.

    Args:
        text_to_analyze (str): Input text.

    Returns:
        dict | None: Emotion scores dictionary or None if invalid.
    """

    if not text_to_analyze:
        return None

    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    headers = {
        "grpc-metadata-mm-model-id":
        "emotion_aggregated-workflow_lang_en_stock"
    }

    payload = {"raw_document": {"text": text_to_analyze}}

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=5
        )
    except requests.exceptions.RequestException:
        return None

    if response.status_code == 400:
        return None

    formatted_response = response.json()

    emotions = formatted_response["emotionPredictions"][0]["emotion"]

    result = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
    }

    # Add dominant emotion
    result["dominant_emotion"] = max(result, key=result.get)

    return result