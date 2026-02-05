# 公式のGPUなし・軽量版APIイメージを使用
FROM downloads.unstructured.io/unstructured-io/unstructured-api:latest

# ポート8000を開放
EXPOSE 8000

# コンテナ起動時にAPIサーバーを立ち上げる設定（デフォルトで設定済みですが念のため）
CMD ["uvicorn", "prepline_general.api.app:app", "--host", "0.0.0.0", "--port", "8000"]