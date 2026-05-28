
from langchain_core.prompts import ChatPromptTemplate


def create_prompt() -> ChatPromptTemplate:

    prompt = ChatPromptTemplate.from_messages(
            [
                ("system", "画像に映る人物が来ている衣装(かばん、靴なども含む)を日本語で全て箇条書きで洗い出し、詳細を教えてください。"),
                ("human", [
                    {
                        "type": "image_url",
                        "image_url": {"url": "data:image/jpeg;base64,{base64_image}"},
                    },
                ]),
            ]
        )
    
    return prompt
