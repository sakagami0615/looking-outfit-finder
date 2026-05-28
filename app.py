import base64
import streamlit as st
from dotenv import load_dotenv
from src.agent.graph import create_graph
from src.agent.nodes.state import State


load_dotenv()

st.title("Looking Outfit Finder")


# 対応画像フォーマット
IMAGE_FORMAT = ["png", "jpeg", "gif", "webp"]

# messagesをセッションに保存
if "messages" not in st.session_state:
    st.session_state.messages = []
messages = st.session_state.messages

# 会話のやり取りを表示
for message in messages:
    with st.chat_message(message["role"]):
        for content in message["content"]:
            if "text" in content:
                st.write(content["text"])
            elif "image" in content:
                st.image(content["image"]["source"]["bytes"], width=280)

# ユーザー入力
prompt = st.chat_input("衣服の画像を選択し、送信してください！", accept_file=True, file_type=IMAGE_FORMAT)

if prompt:
    # ユーザー入力の表示
    with st.chat_message("user"):
        st.write(prompt.text)
        st.image(prompt.files[0], width=280)

    # Converse APIに送信するメッセージを作成
    user_message = {"role": "user", "content": [{"text": prompt.text}]}

    user_message["content"].append(
        {
            "image": {
                "format": prompt.files[0].type.split("/")[1],
                "source": {"bytes": prompt.files[0].getvalue()},
            }
        }
    )
    messages.append(user_message)

    graph = create_graph()    
    initial_state = State(
        base64_image=base64.b64encode(prompt.files[0].getvalue()).decode("utf-8")
    )
    result = graph.invoke(initial_state)

    with st.chat_message("assistant"):
        st.write(result["final_answer"])

    assistant_message = {"role": "assistant", "content": [{"text": result["final_answer"]}]}
    messages.append(assistant_message)
