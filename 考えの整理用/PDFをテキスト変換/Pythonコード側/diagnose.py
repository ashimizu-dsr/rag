import requests
import json

def run_parse():
    url = "http://localhost:8000/general/v0/general"
    file_path = "tebiki_mycar_201910.pdf"  # ファイル名に書き換え

    with open(file_path, "rb") as f:
        files = {"files": (file_path, f)}
        # hi_res戦略（高精度モード）を指定。図や表の解析を有効にする。
        params = {
            "strategy": "hi_res",
            "pdf_infer_table_structure": "true",
            "languages": ["jpn", "eng"] # 日本語OCRを指定
        }
        
        print("解析中... (図が多いと1〜2分かかる場合があります)")
        response = requests.post(url, files=files, data=params)

    if response.status_code == 200:
        # 結果をJSONで保存
        result = response.json()
        with open("result.json", "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print("成功！ result.json を作成しました。")
    else:
        print(f"エラー発生: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    run_parse()