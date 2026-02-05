
```mermaid
graph TD
    subgraph "1. 入力・ゲートウェイ層"
    Input[顧客の契約JSON] --> Gate[API Gateway]
    Gate --> Auth{認証・認可}
    end

    subgraph "2. 処理・蓄積層"
    Auth --> Valid{入力チェック}
    Valid -- エラー --> Log[エラーログ]
    Log --> Retry{再試行?}
    Retry -- Yes --> Support[サポート連絡]
    Valid -- OK --> Norm[データの正規化]
    Norm --> Store[(契約データストア)]
    Store --> Audit[データ監査]
    end

    subgraph "3. RAGコア層 (ここが本番)"
    Norm --> Search[ベクトル検索]
    DB[(保険商品DB)] -.-> Search
    Search --> Result[マッチング結果]
    Result --> LLM[LLM: 比較分析]
    end

    subgraph "4. 出力層"
    LLM --> Plans[推奨プラン上位3件]
    Plans --> Report[比較レポート出力]
    end

    style Search fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style LLM fill:#ffebee,stroke:#fe5871,stroke-width:2px
    style DB fill:#e1f5fe,stroke:#01579b,stroke-width:2px
```