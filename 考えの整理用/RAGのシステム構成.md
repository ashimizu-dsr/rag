
```mermaid
graph TD
    subgraph "1. データ管理層 (ナレッジの体系化)"
        DB_Own[自社商品DB: フォルダ/タグ管理]
        DB_Other[他社商品DB: カテゴリ分類]
        Metadata[メタデータ: 年度/特約種別/改定履歴]
        DB_Own --> Metadata
        DB_Other --> Metadata
    end

    subgraph "2. 入力・前処理層 (コンテキスト強化)"
        User_Input[顧客の現状/質問] --> Query_Gen[LLM: 検索クエリ最適化]
        Query_Gen --> Search_Filter{属性フィルタリング<br/>年齢・性別・既契約}
    end

    subgraph "3. RAGコア層 (精度向上ロジック)"
        Search_Filter --> Hybrid_Search[ハイブリッド検索<br/>ベクトル + キーワード]
        Metadata -.-> Hybrid_Search
        Hybrid_Search --> Rerank[リランキング<br/>精度の高い順に並べ替え]
        Rerank --> Score_Check{スコア判定<br/>DTAエッセンス}
        Score_Check -- 低スコア --> Refuse[「不明・追加質問」ルート]
        Score_Check -- 高スコア --> Context_Const[コンテキスト構築]
    end

    subgraph "4. 出力・検証層 (説明責任と改善)"
        Context_Const --> Final_LLM[LLM: 比較分析・回答生成]
        Final_LLM --> Output[回答 + 出典URL/ファイル名]
        Output --> Feedback[ユーザー評価: 正誤ボタン]
        Feedback --> DB_Own
    end

    style Score_Check fill:#fff9c4,stroke:#fbc02d
    style Metadata fill:#e1f5fe,stroke:#01579b
    style Rerank fill:#fce4ec,stroke:#f06292
```