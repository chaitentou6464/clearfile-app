# クリアファイル

10枚綴じのクリアファイルアプリ。書類の写真やPDFを表と裏に入れて、付箋も貼れます。
ホーム画面に追加するとアプリとして使え、オフラインでも動きます。書類はスマホの中にだけ保存されます。

## 目標達成マネージャー
- `target/` … スタッフ用アプリ（https://chaitentou6464.github.io/clearfile-app/target/）
- `manager/` … 店長・管理者用アプリ（https://chaitentou6464.github.io/clearfile-app/manager/）。`manager/index.html` は `target/index.html` のコピーで、違うのは `<title>` と apple-touch-icon だけ。パスに `/manager/` が入ると「メンバー」タブが出る。target を直したら manager と shared にもコピーすること（違うのは `<title>` と apple-touch-icon だけ）。
- `shared/` … お店の共用端末用アプリ（https://chaitentou6464.github.io/clearfile-app/shared/）。これも `target/index.html` のコピー。パスに `/shared/` が入ると、名前を選ぶ画面・メンバーごとのデータ（localStorage の `shared_v1`）・店長の暗証番号つきメンバー欄になる。
- `team.html` … クリアファイルの本棚から開く「スタッフ実績」。manager と同じ保存場所（localStorage の `team_v1`）を使う。

- `cloud/` … サーバー版（Supabase）。https://chaitentou6464.github.io/clearfile-app/cloud/ 。これも `target/index.html` のコピーで、パスに `/cloud/` が入るとログイン・自動保存・店長のメンバー欄（役割が店長の人だけ）になる。サーバー側の設定は `cloud/setup.sql`（`cloud/setup.html` からコピーできる）。Supabase の Authentication で「Confirm email」をオフにしておくこと。

## 本格導入版（サーバー：Supabase）
- `staff/` スタッフ用（自分の実績を入力）
- `store/` 店長用（スタッフ別グラフ・店舗内ランキング・店舗合計）
- `hq/` 本部用（店舗合計・店舗ランキング・スタッフ別・全体ランキング・店舗追加）
- どれも `target/index.html` のコピー（title と apple-touch-icon だけ違う）。パスで動きが変わる。

## 目標達成マネージャー改（takami）
- `takami/` … https://chaitentou6464.github.io/clearfile-app/takami/
- 2026-11-26 入力を作り直し（マインドマップ方式）。データは localStorage の `takami_v3`（11月までの `takami_v2` は残してあり、⚙からファイルに保存できる）。
- 入力の項目とポイントは `index.html` の `MAP_TEXT`（マインドマップをそのまま字下げで書いたもの）。`(F 名前 ◯pt)`＝フェニックス、`(S 名前 ◯pt)`＝ソフトバンク。マインドマップが更新されたらここを書き換える。
- タブ：入力（回線／オプション／固定・電気・他／端末／SBswipe／アクセサリーを別々に登録）／実績確認（月間・期間指定、左上でSB⇄フェニックス）／ポイント／カレンダー（休み・フリーメモ・店長/部長へ報告）。⚙で目標（足切り・目標）とバックアップ。

## 施策キャンペーン確認
- `campaign/` … https://chaitentou6464.github.io/clearfile-app/campaign/
- 施策を登録して、手続き（MNP・機種変更など）や機種名・「一括1円」などで検索するアプリ。言い換え（機変＝機種変更、のりかえ＝MNP、アイフォン＝iPhone など）にも対応。
- データは端末の中だけ（localStorage の `campaign_v1`、写真は IndexedDB の `campaign_photos`）。メニューからファイルで送る・読み込むができる。

## ブラックジャック戦略
- `blackjack/` … https://chaitentou6464.github.io/clearfile-app/blackjack/
- テーブル：本物のテーブル風の画面で1ゲームずつ進める。カードを配られた順に押すと「あなた→ディーラー→あなた」と自動で入力先が切り替わり、おすすめの動き・勝率・ディーラーの結果（勝ち/負け）が出る。ヒット/スタンド/ダブル/スプリットのボタンで流れを進める。スプリットは最大4手まで（手ごとにおすすめ・勝率・勝ち負け、合計の倍率を表示。Aのスプリットは1枚ずつで自動で次の手へ。「1枚戻す」でスプリットも戻せる）。
- 人数：テーブルは最大5人（自分含む）。人数を選ぶと、ほかの人の席が出て、配る順番（あなた→ほかの人→ディーラー→あなた→ほかの人）で入力先が自動で切り替わる。席をタップするとその人に入力。
- 残りカード：デッキ数×52枚から、入れたカードを1枚単位で引いて残りを計算（ランクごとの枚数と次に出る確率、Hi-Loのカウント）。勝率もこの残りカードから計算。捨て札のまとめ入力・シャッフル（最初に戻す）もここ。
- 戦略表（設定のルールで自動で変わる）・練習（正解率・よく間違える手）。
- データは端末の中だけ（localStorage の `blackjack_v1`：opt / shoe / game / drill）。

## 貯金アプリ
- `chokin/` … https://chaitentou6464.github.io/clearfile-app/chokin/
- 月ごとに収入（給料・ボーナスなど複数欄）と支出（欄は表や⚙で追加・削除）を入れると、貯金の合計・月の平均・目標達成度が出る。「表」タブで月ごとの一覧と総計。
- データは端末の中だけ（localStorage の `chokin-app-v1`）。「🔗 共有」でデータ全体を圧縮してURLの `#d=` に入れ、ほかの端末で開くと読み込める（その時点のコピー。自動同期ではない）。

## 訴求メリットノート
- `merit/` … https://chaitentou6464.github.io/clearfile-app/merit/
- 大項目（例：PayPayカード）→ 種類（ノーマル・ゴールド・家族カード）をプルダウンで開閉し、種類ごとに「メリット」「キャンペーン（名前・内容・終了日。いくつでも）」「注意点」を書けるノート。タブは1つ。検索・全開/全閉つき。
- データは端末の中だけ（localStorage の `meritNote.v1`）。「⋯その他」から文字でバックアップをコピー・貼り付けて復元、またはファイルから復元。

## レシピノート（旧：レシピ帳）
- `recipe/` … https://chaitentou6464.github.io/clearfile-app/recipe/
- 2026-12-14 作り直し（手書きの図どおり）。レシピごとに大項目・中項目・小項目を自由に設定。レシピ名・何人前・所要時間・カロリー・写真1枚・材料（名前／数量／単位のプルダウン）・作り方（▲▼で並べ替え）・摂取できる栄養（名前／量／g・mg・μg）を記録。
- ホーム：キーワード検索（料理名・項目・時間・人前・kcal・材料・作り方・栄養すべて対象、スペース区切りで「かつ」。「30分」「1時間」「1時間半」「45分以内」と打つとその時間以内のレシピだけを短い順に表示。所要時間は toMin() で分になおす）＋大中小項目のプルダウンでしぼりこみ。レシピ画面の項目をタップするとその項目でしぼりこんだ一覧へ。
- レシピ画面の一番下「このレシピを写真で保存」：canvasでレシピを1枚の画像（幅1080）にして共有シートを開く→「画像を保存」で写真アプリへ。共有が使えない時は画像を表示して長押し保存。
- データは端末の中だけ（localStorage の `recipe_v2`、写真は IndexedDB の `recipe_photos`）。「⋯」からファイルに保存（写真も入る）・読み込み。最初の版の `recipe_v1` は使っていない。

- 栄養の表示切替：レシピ画面の栄養の枠で「主要（たんぱく質・脂質・炭水化物・食塩相当量）／すべて」。選んだ方は localStorage の `recipe_nutmode` に残り、写真保存の画像もこれに合わせる。
- 栄養の自動計算（編集画面「材料から自動で計算する」）：`recipe/foods.js` に文部科学省「日本食品標準成分表（八訂）増補2023年」全2538食品（kcal＋14栄養素/100g、Tr・未測定は0）。元の整形CSVは github.com/w918968-sudo/jp-food-and-prefecture-data（CC BY 4.0）。よく使う材料名→食品番号・1個/1枚などの重さ・大さじ1の重さは `recipe/tools/aliases.txt`、`tools/build.py` で foods.js を作り直す（CSVのパスは書きかえて使う）。材料ごとに食品を選び直す（i.f＝食品番号、i.fn＝その時の材料名）・g数を直す（i.g、i.gk＝その時の数量|単位）ことができ、レシピに保存される。少々・適量は0g。

## 獲得方法メモ
- `kakutoku/` … https://chaitentou6464.github.io/clearfile-app/kakutoku/
- 項目（PayPayカード・でんき など）ごとに獲得方法（タイトル＋トーク・流れ・コツ）を記録。「よく獲れる方法」に★をつけると項目内で上に出る。項目は▲▼で並べ替え。ホームの検索で項目名・中身からさがせる（当たった文字に色）。
- データは端末の中だけ（localStorage の `kakutoku_v1`）。「⋯」メニューからファイルに保存・読み込み。
