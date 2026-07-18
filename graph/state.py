from typing import List, Optional

from pydantic import BaseModel, Field

from models.schemas import (
    VideoIntent,
    ImageAnalysis,
    Storyboard,
    RemotionScript,
)


class PipelineState(BaseModel):
    """
    Shared state used by every LangGraph node.
    """

    # User input
    user_prompt: str

    image_folder: str

    # Intent Parser output
    video_intent: Optional[VideoIntent] = None

    # Image Analyzer output
    image_analysis: List[ImageAnalysis] = Field(default_factory=list)

    # Storyboard Writer output
    storyboard: Optional[Storyboard] = None

    # Script Generator output
    remotion_script: Optional[RemotionScript] = None

    # Compiler
    compile_success: bool = False

    compile_error: Optional[str] = None

    retry_count: int = 0

    # Renderer
    output_video: Optional[str] = None