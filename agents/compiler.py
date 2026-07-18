from pathlib import Path

from graph.state import PipelineState


def compiler(state: PipelineState) -> PipelineState:
    """
    Validate the generated Remotion script and
    save it for rendering.
    """

    script = state.remotion_script

    if script is None:
        state.compile_success = False
        state.compile_error = "No Remotion script generated."
        state.retry_count += 1
        return state

    if not script.code.strip():
        state.compile_success = False
        state.compile_error = "Generated script is empty."
        state.retry_count += 1
        return state

    try:
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        script_path = output_dir / "generated_remotion.tsx"

        script_path.write_text(
            script.code,
            encoding="utf-8"
        )

        state.compile_success = True
        state.compile_error = None

    except Exception as e:
        state.compile_success = False
        state.compile_error = str(e)
        state.retry_count += 1

    return state