# Requirements Document

## Project Description (Input)
保険共済比較アプリ（自動車保険対応）
現在の自動車保険や共済の契約内容を入力すると、他の保険会社のどの商品や特約にあたるかをRAGで判断し、最適な保険会社・契約や、その理由などを出力してくれるアプリ。
従来は、保険や共済の窓口担当が経験から、他社の契約状況を自社に当てはめるとどうなるかを考えていたが、それを、RAGで自動的にできるようにすることを目的としている。

**想定入力データ構造例**:
- 契約基本情報: 保険会社名、商品名、証券番号、契約日、保険期間、年間保険料、支払方法
- 契約者情報: 氏名、住所
- 車両情報: 車名、車種、登録番号、使用目的、ノンフリート等級、事故歴期間
- 運転者条件: 年齢条件、範囲条件、免許色
- 補償内容: 対人賠償、対物賠償、人身傷害、車両保険（それぞれ限度額・免責金額含む）
- 特約リスト: 対物超過修理費用補償特約、弁護士費用特約等

## Requirements

### Requirement 1: 契約情報入力API
**Objective:** 自動車保険の契約情報を構造化されたJSON形式で受け取り、RAG処理のための正確なデータ基盤を構築する

#### Acceptance Criteria
1. The システム shall JSON形式で以下の情報を受け取る：契約基本情報（保険会社名、商品名、証券番号、契約日、保険期間、年間保険料、支払方法）、契約者情報（氏名、住所）、車両情報（車名、車種、登録番号、使用目的、ノンフリート等級、事故歴期間）、運転者条件（年齢条件、範囲条件、免許色）、補償内容（対人賠償、対物賠償、人身傷害、車両保険）、特約リスト
2. When 契約データが送信される, the システム shall 必須フィールド（company_name、product_name、contract_date、insurance_period、annual_premium、coverage_details）の存在を検証する
3. The システム shall 数値項目（annual_premiumは正の数、車両保険のagreed_value・deductibleは0以上）の妥当性を検証する
4. The システム shall 日付項目（contract_date）がYYYY-MM-DD形式であることを検証する
5. The システム shall 保険期間（insurance_period）が"YYYY-MM-DD to YYYY-MM-DD"形式であることを検証する
6. If 必須フィールドが欠けている、または妥当性検証に失敗した場合, then the システム shall 具体的なエラー内容とフィールド名を含むエラーレスポンスを返す
7. The システム shall オプション項目（policy_number、vehicle_info、driver_conditions等）が未指定の場合でも処理を継続する
8. The システム shall 補償内容（coverage_details）の各補償項目（liability_bodily、liability_property、personal_injury、vehicle_damage）を個別に解析可能な形式に変換する
9. The システム shall 特約リスト（special_clauses）が配列形式で送信された場合、各特約名を抽出してRAG検索用のテキストに変換する
10. The システム shall "unlimited"等の文字列で表現された補償限度額を数値または特殊フラグとして正規化する

### Requirement 2: RAGベース商品マッチング機能
**Objective:** RAG技術を用いて、入力された契約内容から他社の対応商品・特約を自動的に特定する

#### Acceptance Criteria
1. When 契約情報が送信される, the システム shall ベクトルデータベースから類似商品情報を検索する
2. The システム shall 商品名・特約内容・補償範囲の埋め込みベクトルを生成する
3. The システム shall コサイン類似度またはユークリッド距離で類似度を計算する
4. When マッチング処理が完了する, the システム shall 類似度の高い順に他社商品リストを生成する
5. The システム shall 各マッチング結果に信頼度スコア（0.0～1.0）を付与する
6. If 類似度スコアが閾値（0.7）未満の場合, then the システム shall 「類似商品なし」を返す
7. The システム shall Top-K（デフォルト5件）の検索結果を返す

### Requirement 3: RAG生成による最適保険提案機能
**Objective:** RAGの生成機能を活用し、マッチング結果に基づいて最適な保険プランと推奨理由を自動生成する

#### Acceptance Criteria
1. When マッチング結果が生成される, the システム shall 検索結果をコンテキストとしてLLMに渡す
2. The システム shall 保険料・補償内容・顧客ニーズを考慮したプロンプトを生成する
3. The システム shall LLMから最適な保険プラン上位3件の推奨を取得する
4. The システム shall 各推奨プランについて選定理由を自然言語で生成する
5. The システム shall 現契約との差分（保険料差額、補償範囲の変更点）を含む比較情報を生成する
6. If LLM生成に失敗する場合, then the システム shall マッチング結果のみを返す

### Requirement 4: RAG知識ベース管理機能
**Objective:** RAG検索のための保険商品データベースを構築・管理し、ベクトルインデックスを最新状態に保つ

#### Acceptance Criteria
1. The システム shall 保険会社の商品情報・特約内容・約款データをベクトル化して保存する
2. When 新規商品データがアップロードされる, the システム shall 埋め込みモデルを使用してベクトル埋め込みを生成する
3. The システム shall ベクトルデータベース（ChromaDB/Pinecone/Milvus等）にインデックスを作成する
4. The システム shall 商品データの追加・更新・削除APIを提供する
5. When データベースが更新される, the システム shall 更新履歴とタイムスタンプを記録する
6. The システム shall インデックスの再構築機能を提供する
7. The システム shall 登録されている商品データの件数・最終更新日時を取得する機能を持つ

### Requirement 5: RAGパイプライン性能要件
**Objective:** RAG技術検証のため、実用的な応答速度と検索精度を確保する

#### Acceptance Criteria
1. The システム shall RAGマッチング処理（ベクトル検索）を3秒以内に完了する
2. The システム shall LLM生成を含む全処理を10秒以内に完了する
3. The システム shall 埋め込み生成処理を1件あたり500ms以内に完了する
4. When ベクトルデータベースのサイズが1万件を超える, the システム shall 検索性能を劣化させない
5. The システム shall 検索精度（Recall@5）が80%以上を達成する

