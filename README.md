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
- 2026-12-14 夜に大きく作り直し（v3）。下のバー［項目設定］［＋レシピを追加］。
- 項目設定：タブ「大・中・小の項目」（db.cats のツリー。名前変更はレシピにも反映、削除するとそのレシピの項目は空に）と「材料」（db.mats）。
- 材料 m＝{id,n,al:[別名],unit:レシピに入れた時の単位,base:{q,u}:栄養の基準量,v:[kcal＋14栄養素],conv:{個:50…}:単位→g,s:大さじ1のg,code:成分表の食品番号}。最初は `foods.js` の alias（約130品）から作る。成分表（2538品）からも追加でき、数値を手で変えると「自分で入力」。
- レシピ入力：項目は設定した中からプルダウン3つ。材料は打つと候補（登録済み→成分表→新しく登録）、選ぶと単位が自動。kcal は材料から自動（1人前）、栄養の入力欄はなし（保存時に calcRecipe で r.kcal / r.nut を作る）。入力中は DRAFT に残るので、設定画面に行って戻れる（未登録の材料を登録→その行に自動でつながる）。
- レシピ画面：左に題名（線は写真の横まで）・人前・時間・kcal・項目、右に写真。材料は1列、右に栄養の枠（「主要／すべて」切替：localStorage `recipe_nutmode`）。一番下「このレシピを写真で保存」（canvas で幅1080の画像→共有シート。画像は最初の版の並び：題名・人前などと写真→項目→材料（1列）と栄養の枠→作り方。2026-12-14 本人の指定でこの並び・サイズに固定）。
- 1日の目安％：項目設定の「ユーザー」タブ（db.user＝ニックネーム・性別・年代・運動量・月経）。値は厚生労働省「日本人の食事摂取基準（2025年版）」18歳以上（index.html の DRI）。脂質はエネルギーの25%、炭水化物は57.5%で計算。コレステロールは基準がないので％なし。
- 材料の候補は、選ぶか候補と入力欄以外をさわるまで消えない（キーボードを閉じても残る）。
- 検索：料理名・項目・材料・作り方・栄養。「30分」「1時間半」などはその時間以内を短い順に。
- データ：localStorage `recipe_v2`（recipes / cats / mats）、写真は IndexedDB `recipe_photos`。「⋯」からファイルに保存・読み込み（項目・材料も入る）。
- 栄養データ：文部科学省「日本食品標準成分表（八訂）増補2023年」を加工（`recipe/foods.js`、作り方は `recipe/tools/`。元CSV github.com/w918968-sudo/jp-food-and-prefecture-data CC BY 4.0）。

## 獲得方法メモ
- `kakutoku/` … https://chaitentou6464.github.io/clearfile-app/kakutoku/
- 項目（PayPayカード・でんき など）ごとに獲得方法（タイトル＋トーク・流れ・コツ）を記録。「よく獲れる方法」に★をつけると項目内で上に出る。項目は▲▼で並べ替え。ホームの検索で項目名・中身からさがせる（当たった文字に色）。
- データは端末の中だけ（localStorage の `kakutoku_v1`）。「⋯」メニューからファイルに保存・読み込み。
