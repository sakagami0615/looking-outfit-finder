
import os
import httpx
from dotenv import load_dotenv
from src.ec.datatype import SearchItem, SearchResult


load_dotenv()


def search_items(
    keyword: str,
    page: int = 1,
    hits: int = 30,
    genre_id: int | None = None,
    shop_code: str | None = None,
    item_code: str | None = None,
    sort: str | None = None,
    min_price: int | None = None,
    max_price: int | None = None
) -> SearchResult:
    """楽天市場の商品を検索

    Args:
        keyword (str): 検索キーワード
        page (int, optional): ページ番号 (デフォルト1)
        hits (int, optional): 取得件数 (デフォルト30)
        genre_id (int | None, optional): ジャンルID (任意)
        shop_code (str | None, optional): ショップコード (任意)
        item_code (str | None, optional): 商品コード (任意)
        sort (str | None, optional): ソート方法 (任意)
        min_price (int | None, optional): 最小価格 (任意)
        max_price (int | None, optional): 最大価格 (任意)

    Returns:
        SearchResult: 索結果の商品情報
    
    Reference: https://webservice.rakuten.co.jp/documentation/ichiba-item-search
    """

    # APIキーを環境変数から取得
    app_id = os.getenv("RAKUTEN_APPLICATION_ID")
    if not app_id:
        return SearchResult(is_error=True, error_message="楽天アプリケーションID(RAKUTEN_APPLICATION_ID)が設定されていません。")

    # APIエンドポイントとパラメータの設定
    url = "https://app.rakuten.co.jp/services/api/IchibaItem/Search/20220601"
    params = {
        "applicationId": app_id,
        "keyword": keyword,
        "format": "json",
        "hits": hits,
        "page": page,
    }

    # 任意パラメータの追加
    if genre_id is not None:
        params["genreId"] = genre_id
    if shop_code is not None:
        params["shopCode"] = shop_code
    if item_code is not None:
        params["itemCode"] = item_code
    if sort is not None:
        params["sort"] = sort
    if min_price is not None:
        params["minPrice"] = min_price
    if max_price is not None:
        params["maxPrice"] = max_price

    try:
        # APIリクエストの送信
        response = httpx.get(url, params=params)
        response.raise_for_status()  # HTTPエラーチェック
        data = response.json()

        # 検索結果の取得
        if "Items" not in data or len(data["Items"]) == 0:
            return SearchResult(is_error=True, error_message=f"[検索エラー] keyword ({keyword}) に一致する商品は見つかりませんでした。")

        # 商品情報の整形
        result = SearchResult()
        for item_data in data["Items"]:
            item = item_data["Item"]
            result.items.append(SearchItem(
                item_name=item["itemName"],
                shop_name=item["shopName"],
                price=item["itemPrice"],
                n_review=item["reviewCount"],
                review_average=item["reviewAverage"],
                url=item["itemUrl"],
            ))
        return result

    except httpx.HTTPStatusError as e:
        return SearchResult(is_error=True, error_message=f"[APIリクエストエラー(HTTP {e.response.status_code}] {e.response.text})")
    except httpx.RequestError:
        return SearchResult(is_error=True, error_message="[ネットワークエラー] APIへの接続に失敗しました")
    except Exception as e:
        return SearchResult(is_error=True, error_message=f"[Exception] {str(e)}")
