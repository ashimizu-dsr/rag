
```mermaid
graph TD
    %% 外部入力
    Input1[他社商品DB: カテゴリ分類]
    Input2[自社商品DB: フォルダ/タグ管理]
    
    %% インデックス作成段階（準備）
    subgraph "ナレッジ・インデックス構築"
        Metadata[メタデータ: 年度/特約種別/改定履歴]
        Vector[ベクトル・キーワード Index]
        Graph[ナレッジグラフ Index<br/>'特約間の依存関係・法改正の繋がり']
    end
    
    Input1 & Input2 --> Metadata
    Input2 --> Vector
    Input2 --> Graph

    %% ユーザー入力とクエリ処理
    User[顧客の現状/質問] --> LLM_Query[LLM: 検索クエリ最適化]
    LLM_Query --> Filter{属性フィルタリング<br/>年齢・性別・既契約}

    %% 検索プロセス（ここが強化ポイント）
    Filter -. フィルタ適用 .-> SearchEngine
    
    subgraph SearchEngine ["トリプル・ハイブリッド検索"]
        direction LR
        S1[ベクトル検索<br/>意味の類似性]
        S2[キーワード検索<br/>単語の完全一致]
        S3[グラフ検索<br/>構造・関係性の抽出]
    end

    Metadata --> SearchEngine
    Vector --> S1 & S2
    Graph --> S3

    %% 検索後の処理
    SearchEngine --> Rerank[リランキング<br/>精度の高い順に並べ替え]
    Rerank --> Score{スコア判定<br/>DTAエッセンス}

    %% 分岐
    Score -- スコア高 --> Context[コンテキスト構築<br/>'検索結果 + グラフの繋がり']
    Score -- スコア低 --> Unknown["不明・追加質問 ルート"]

    %% 回答生成
    Context --> LLM_Gen[LLM: 比較分析・回答生成]
    LLM_Gen --> Final[回答 + 出典URL/ファイル名]
    Final --> Evaluation[ユーザー評価: 正誤ボタン]

    %% フィードバック
    Evaluation -. フィードバック .-> Input2
```