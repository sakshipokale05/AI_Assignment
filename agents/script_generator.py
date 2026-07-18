from config import get_text_llm
from graph.state import PipelineState
from models.schemas import RemotionScript
from rag.vector_store import search_documents

# Initialize Gemini model
llm = get_text_llm()


def script_generator(state: PipelineState) -> PipelineState:
    """
    Generates Remotion React code from the storyboard
    using the local RAG knowledge base.
    """
    storyboard = state.storyboard

    storyboard_text = f"""
Title: {storyboard.title}

Total Duration: {storyboard.total_duration} seconds

Scenes:
"""

    for scene in storyboard.scenes:
        storyboard_text += f"""

----------------------------------------
Scene {scene.scene_number}
----------------------------------------

Visual Description:
{scene.visual_description}

Narration:
{scene.narration}

Duration:
{scene.duration} seconds

Camera Motion:
{scene.camera_motion}

Transition:
{scene.transition}

Caption:
{scene.caption}

Animation:
{scene.animation}
"""

    rag_query = """
Remotion
React
Composition
Sequence
Animation
Transition
Image
Audio
Best Practices
"""

    rag_results = search_documents(rag_query, k=5)

    rag_context = "\n\n".join(
        doc.page_content for doc in rag_results
    )

    prompt = f"""
You are an expert React and Remotion developer.

Your task is to generate production-quality
Remotion React code for the storyboard.

STORYBOARD

{storyboard_text}

REFERENCE KNOWLEDGE (RAG)

{rag_context}

PREVIOUS COMPILER ERROR

{state.compile_error if state.compile_error else "None"}

TASK

Generate complete Remotion React code.

Requirements:

1. Create one React component.

2. Use Remotion components appropriately such as:
   - Composition
   - Sequence
   - AbsoluteFill
   - Img
   - interpolate
   - spring (if appropriate)

3. Implement every storyboard scene.

4. Respect scene durations.

5. Display captions.

6. Implement transitions.

7. Implement animations.

8. Use clean React code.

9. Follow Remotion best practices.

10. Return ONLY structured output matching the
RemotionScript schema.

The generated React code must be complete,
valid and ready to compile.
"""
    structured_llm = llm.with_structured_output(RemotionScript)

    remotion_script = structured_llm.invoke(prompt)

    state.remotion_script = remotion_script

    return state