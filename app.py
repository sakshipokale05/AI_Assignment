from pathlib import Path

from graph.workflow import build_graph
from graph.state import PipelineState


def main():
    """
    Entry point for the AI Video Generation pipeline.
    """

    print("AI Video Generator")

    user_prompt = input("Enter your video prompt:\n> ").strip()

    image_folder = input(
        "\nEnter the folder path containing images:\n> "
    ).strip()

    if not Path(image_folder).exists():
        print("\nError: Image folder does not exist.")
        return

    initial_state = PipelineState(
        user_prompt=user_prompt,
        image_folder=image_folder
    )

    graph = build_graph()

    try:
        final_state = graph.invoke(initial_state)

    except Exception as e:
        print("\nPipeline execution failed.")
        print(f"Error: {e}")
        return

    print("VIDEO INTENT")

    print(final_state.video_intent)

    print("IMAGE ANALYSIS")

    print(final_state.image_analysis)

    print("STORYBOARD")
 
    print(final_state.storyboard)

    print("REMOTION SCRIPT")

    if final_state.remotion_script:
        print(final_state.remotion_script.code)
    else:
        print("No Remotion script generated.")

    print("COMPILER STATUS")

    print("Compilation Successful :", final_state.compile_success)
    print("Compilation Error      :", final_state.compile_error)

    print("OUTPUT VIDEO")

    if final_state.output_video:
        print(final_state.output_video)
    else:
        print("No output video generated.")

    print("PIPELINE COMPLETED")
    
if __name__ == "__main__":
    main()