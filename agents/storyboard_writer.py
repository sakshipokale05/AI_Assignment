from config import get_text_llm
from graph.state import PipelineState
from models.schemas import Storyboard
from rag.vector_store import search_documents

# Initialize Gemini model
llm = get_text_llm()


def storyboard_writer(state: PipelineState) -> PipelineState:
    """
    Generates a storyboard using:
    - Parsed video intent
    - Image analyses
    - Local RAG knowledge base
    """
    intent = state.video_intent
    image_analyses = state.image_analysis
    image_analysis_text = ""

    moods = []

    for index, analysis in enumerate(image_analyses, start=1):

        moods.append(analysis.mood)

        image_analysis_text += f"""

Image {index}

Scene Description:
{analysis.scene_description}

Detected Objects:
{", ".join(analysis.detected_objects) if analysis.detected_objects else "None"}

People Count:
{analysis.people_count}

Dominant Colors:
{", ".join(analysis.dominant_colors) if analysis.dominant_colors else "Unknown"}

Mood:
{analysis.mood}

Recommended Camera Motion:
{analysis.recommended_camera_motion}

"""

    rag_query = f"""
Style: {intent.style}
Pacing: {intent.pacing}
Caption Tone: {intent.caption_tone}
Transition Style: {intent.transition_style}
Moods: {", ".join(moods)}
"""
    rag_results = search_documents(rag_query, k=3)

    rag_context = "\n\n".join(
        doc.page_content
        for doc in rag_results
    )

    prompt = f"""
You are an expert storyboard designer.

Your task is to create a professional storyboard
for a short AI-generated video.

VIDEO INTENT

Style:
{intent.style}

Pacing:
{intent.pacing}

Caption Tone:
{intent.caption_tone}

Transition Style:
{intent.transition_style}

Duration:
{intent.duration_seconds} seconds

IMAGE ANALYSIS

{image_analysis_text}

REFERENCE KNOWLEDGE (RAG)

{rag_context}

TASK

Create a storyboard.

Requirements:

1. Split the video into logical scenes.

2. Use ALL uploaded images.

3. Suggest realistic camera movement for every scene.

4. Specify transitions between scenes.

5. Generate captions for every scene.

6. Suggest animations or visual effects.

7. Keep scene durations realistic.

8. Follow the requested pacing.

9. Follow the requested transition style.

10. Follow the requested caption tone.

11. Ensure the total duration is close to the requested duration.

Return ONLY structured output matching the Storyboard schema.
"""
    
    structured_llm = llm.with_structured_output(Storyboard)

    storyboard = structured_llm.invoke(prompt)

    state.storyboard = storyboard

    return state