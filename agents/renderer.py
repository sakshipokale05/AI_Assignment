from pathlib import Path

from graph.state import PipelineState


def renderer(state: PipelineState) -> PipelineState:
    """
    Renderer node.

    Normally this node would invoke the Remotion renderer.
    For this assignment, we verify that the generated
    Remotion script exists.
    """

    script_path = Path("output/generated_remotion.tsx")

    if script_path.exists():
        state.output_video = str(script_path)
    else:
        state.output_video = None

    return state