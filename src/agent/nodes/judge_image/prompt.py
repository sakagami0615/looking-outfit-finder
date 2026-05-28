
from langchain_core.prompts import ChatPromptTemplate


def create_prompt() -> ChatPromptTemplate:

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "画像に衣装を着た人が写っているかどうかを判定してください。また、その判定理由を日本語で端的に説明してください。"),
            ("human", [
                {
                    "type": "image_url",
                    "image_url": {"url": "data:image/jpeg;base64,{base64_image}"},
                },
            ]),
        ]
    )
    
    return prompt
