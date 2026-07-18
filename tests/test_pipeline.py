from models.schemas import VideoIntent, ImageAnalysis


def test_video_intent():
    intent = VideoIntent(
        style="cinematic",
        pacing="slow",
        caption_tone="emotional",
        transition_style="fade",
        duration=30
    )

    assert intent.style == "cinematic"
    assert intent.duration == 30


def test_image_analysis():
    analysis = ImageAnalysis(
        filename="sample.jpg",
        scene_description="Bride walking down the aisle",
        objects=["Bride", "Flowers"],
        people_count=1,
        dominant_colors=["white", "pink"],
        mood="happy",
        camera_motion="slow pan"
    )

    assert analysis.filename == "sample.jpg"
    assert analysis.people_count == 1