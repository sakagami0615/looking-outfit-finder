from typing import Any
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.runnables import RunnablePassthrough

from src.agent.nodes.state import State
from src.agent.nodes.judge_image.prompt import create_prompt
from src.agent.nodes.judge_image.structured_output import JudgeImageCategory


def judge_image_node(state: State, llm: BaseChatModel) -> dict[str, Any]:
    base64_image = state.base64_image

    chain = (
        {"base64_image": RunnablePassthrough()}
        | create_prompt()
        | llm.with_structured_output(JudgeImageCategory)
    )

    result: JudgeImageCategory = chain.invoke(base64_image)

    output = {
        "outfit_judgement": result.is_outfit,
        "outfit_judgement_result": result.reason
    }
    if not result.is_outfit:
        output["final_answer"] = result.reason

    return output
