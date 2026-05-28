from typing import Any

from src.agent.nodes.state import State
from src.ec import rakuten_search


def search_costume_node(state: State) -> dict[str, Any]:
    costumes = state.extract_costumes

    messages = []

    for costume in costumes:
        name = costume.name
        color = costume.color
        desc = " ".join(costume.descriptions)

        search_result = rakuten_search.search_items(
            keyword=f"{name} {color} {desc}",
            hits=3,
            sort="standard",
        )

        # TODO: エラー時のメッセージを見栄えは調整必要
        #if search_result.is_error:
        #    return {
        #        "final_answer": search_result.error_message
        #    }
        
        messages.append(f"### {name}")
        for item in search_result.items:
            # 商品リンクを表示
            messages.append(f"- [{item.item_name}]({item.url})")
            
            # TODO: 商品情報の表示はスキップ
            #messages.append(f"`値段` {item.price} 円 / `レビュー(平均値, 件数)` {(item.review_average, item.n_review)}")


    return {
        "final_answer": "  \n".join(messages)
    }
