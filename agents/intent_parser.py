from langchain_core.prompts import ChatPromptTemplate

from config import get_text_llm
from graph.state import PipelineState
from models.schemas import VideoIntent

# Initialize Gemini model
llm = get_text_llm()

# Structured output
structured_llm = llm.with_structured_output(VideoIntent)

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert Intent Parser.

Your task is to analyze a user's request for AI video generation.

Extract:

- style
- pacing
- caption_tone
- transition_style
- duration_seconds

If any information is missing, infer reasonable defaults.

Return ONLY structured output.
""",
        ),
        (
            "human",
            "{user_prompt}",
        ),
    ]
)


def intent_parser(state: PipelineState) -> PipelineState:
    """
    LangGraph agent that parses the user's prompt
    into a VideoIntent object.
    """

    chain = prompt | structured_llm

    video_intent = chain.invoke(
        {
            "user_prompt": state.user_prompt
        }
    )

    state.video_intent = video_intent

    return state