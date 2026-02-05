from unstructured.partition.pdf import partition_pdf
import json

def diagnose_layout(pdf_path):
    # 高精度（hi_res）モードで解析
    # これにより、図や表のレイアウトを「座標」や「カテゴリ」付きで抜き出します
    elements = partition_pdf(
        filename=pdf_path,
        strategy="hi_res",           # 図や表の解析には必須
        infer_table_structure=True,   # 表の中身を構造化する
    )

    # 確認用に、各要素の「カテゴリ」と「内容」を整理
    results = []
    for el in elements:
        results.append({
            "type": el.category,      # Title, Table, NarrativeText など
            "text": el.text
        })

    # JSONとして保存（これを見れば、AIの「視点」がわかります）
    with open("unstructured_result.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print("解析完了。unstructured_result.json を確認してください。")

# 実行
diagnose_layout("tebiki_mycar_201910.pdf")