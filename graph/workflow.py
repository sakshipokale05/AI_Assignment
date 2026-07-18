from langgraph.graph import StateGraph, END

from graph.state import PipelineState

from agents.intent_parser import intent_parser
from agents.image_analyzer import image_analyzer
from agents.storyboard_writer import storyboard_writer
from agents.script_generator import script_generator
from agents.compiler import compiler
from agents.renderer import renderer

def compile_router(state: PipelineState):
    """
    Decide what to do after compilation.
    """

    if state.compile_success:
        return "renderer"

    if state.retry_count >= 3:
        return END

    return "script_generator"

def build_graph():


    workflow = StateGraph(PipelineState)

    workflow.add_node("intent_parser", intent_parser)

    workflow.add_node("image_analyzer", image_analyzer)

    workflow.add_node("storyboard_writer", storyboard_writer)

    workflow.add_node("script_generator", script_generator)

    workflow.add_node("compiler", compiler)

    workflow.add_node("renderer", renderer)

    workflow.set_entry_point("intent_parser")

    workflow.add_edge(
        "intent_parser",
        "image_analyzer"
    )

    workflow.add_edge(
        "image_analyzer",
        "storyboard_writer"
    )

    workflow.add_edge(
        "storyboard_writer",
        "script_generator"
    )

    workflow.add_edge(
        "script_generator",
        "compiler"
    )

    workflow.add_conditional_edges(
        "compiler",
        compile_router,
        {
            "renderer": "renderer",
            "script_generator": "script_generator",
            END: END,
        },
    )

    workflow.add_edge(
        "renderer",
        END
    )

    return workflow.compile()