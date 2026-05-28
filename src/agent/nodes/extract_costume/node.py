from typing import Any
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.runnables import RunnablePassthrough

from src.agent.nodes.state import State
from src.agent.nodes.extract_costume.prompt import create_prompt
from src.agent.nodes.extract_costume.structured_output import Outfit


def extract_costume_node(state: State, llm: BaseChatModel) -> dict[str, Any]:
    base64_image = state.base64_image

    chain = (
        {"base64_image": RunnablePassthrough()}
        | create_prompt()
        | llm.with_structured_output(Outfit)
    )

    result: Outfit = chain.invoke(base64_image)
    return {
        "extract_costumes": result.costumes,
    }
