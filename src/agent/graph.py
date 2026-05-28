from functools import partial
from langgraph.graph import StateGraph, END
from langgraph.graph.state import CompiledStateGraph 
from langchain_openai import ChatOpenAI

from src.agent.nodes.state import State
from src.agent.nodes.extract_costume.node import extract_costume_node
from src.agent.nodes.judge_image.node import judge_image_node
from src.agent.nodes.search_costume.node import search_costume_node

from src.agent.setting import PARAM


def create_graph() -> CompiledStateGraph:

    llm = ChatOpenAI(model_name=PARAM.model.name, temperature=PARAM.model.temperature)
    workflow = StateGraph(State)

    # ノード作成
    workflow.add_node("judge_image", partial(judge_image_node, llm=llm))
    workflow.add_node("extract_costume", partial(extract_costume_node, llm=llm))
    workflow.add_node("search_costume", search_costume_node)

    # 開始ノード設定
    workflow.set_entry_point("judge_image")

    # 条件付きエッジ作成
    workflow.add_conditional_edges(
        "judge_image",
        lambda state: state.outfit_judgement,
        {True: "extract_costume", False: END}
    )

    # エッジ作成
    workflow.add_edge("extract_costume", "search_costume")
    workflow.add_edge("search_costume", END)

    # コンパイル
    compiled = workflow.compile()

    return compiled
