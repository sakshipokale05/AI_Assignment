from pathlib import Path

from langchain_core.messages import HumanMessage

from config import get_vision_llm
from graph.state import PipelineState
from models.schemas import ImageAnalysis

# Initialize Gemini Vision model
vision_llm = get_vision_llm()

structured_llm = vision_llm.with_structured_output(ImageAnalysis)


def analyze_image(image_path: str) -> ImageAnalysis:


    message = HumanMessage(
    content=[
        {
            "type": "text",
            "text": """
Analyze this image.

Return:

- scene_description
- detected_objects
- people_count
- dominant_colors
- mood
- recommended_camera_motion

Return ONLY structured output.
""",
        },
        {
            "type": "image_url",
            "image_url": image_path,
        },
    ]
)

    return structured_llm.invoke([message])


def image_analyzer(state: PipelineState) -> PipelineState:
    """
    LangGraph Image Analyzer node.
    """

    supported_extensions = {
        ".jpg",
        ".jpeg",
        ".png",
        ".webp",
    }

    analyses = []

    image_folder = Path(state.image_folder)

    for image_path in sorted(image_folder.iterdir()):

        if image_path.suffix.lower() not in supported_extensions:
            continue

        analysis = analyze_image(str(image_path))

        analyses.append(analysis)

    state.image_analysis = analyses

    return state