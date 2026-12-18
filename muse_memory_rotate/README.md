---
type: readme
title: "muse_memory_rotate（メモリーの日次ログ・ローテーション）"
description: "Rotate Muse's dated memory logs (~/memory/YYYY-MM-DD.md) out of the loaded memory folder once they pass a user-chosen retention period (e.g. 8, 15 or 30 days): carry still-open items into MEMORY.md, move the file to an archive outside the memory folder with mechanical size verification, and after a second period move archived files into a long-term storage subfolder; nothing is ever deleted. Setup begins by explaining the intent, benefits and downsides to first-time users and proceeds only with their agreement. Sets up a nightly cron job with the chosen numbers baked in; the retention period can be changed later by just asking."
timestamp: 2026-11-30T22:38:48+09:00
---

# muse_memory_rotate（メモリーの日次ログ・ローテーション）

## 何をするスキルか

Museの「日次メモ」（~/memory/YYYY-MM-DD.md）が毎日積み上がって太り、Museの動きが重く・鈍くなるのを防ぐスキルです。

やり方は「太ったら圧縮する」ではなく、「期限が来たら退避する（ローテーション）」です。

- ~/memory/ には、直近 N 日分の日次メモだけを残します（N は使う人が決めます。8日でも、15日でも、1か月でも）
- 期限を過ぎたメモは、まず「まだ終わっていない事項」が残っていないかチェックし、あれば MEMORY.md に拾ってから、メモリーフォルダの外（~/workspace/memory-archive/）へ移します
- 移したファイルは読み込み対象から外れるので頭は軽くなりますが、消えません。退避してから M 日（初期値30日）過ぎた分は、退避先の中の「長期保管」フォルダへ移します。このスキルでファイルを削除することは、一切ありません
- この処理を毎晩の定期ジョブが自動で行います

## なぜ圧縮ではなくローテーションか

- 圧縮は「文章を書き直す」作業で、判断が必要です。Museの状態が悪いときほど、書き直しで大事なことを落とす事故が起きます
- ローテーションは「期限が来たファイルを移すだけ」の機械的な作業なので、状態が悪くても確実に実行できます
- 圧縮しても新しいメモは毎日積み上がるので、総量は戻ります。ローテーションなら総量は「直近 N 日分」で頭打ちになります

## 使い方

1. このスキルを Muse に渡して「メモリーのローテーションをセットアップして」と伝えます
2. 最初に Muse が、この仕組みの「意図・良いこと・悪いこと」を、やわらかい言葉で説明します（意図：古いメモを別の場所へ移して、頭を軽く保つ。大事なことは、しまう前に大事なノートへ書き写す。良いこと：消すことは一切ないので、いつでも読み返せる。悪いこと：しまったメモは普段は思い出せず、思い出すにはひと手間かかる）。納得できたら次へ進みます
3. Muse が今の日次メモの量を測って見せ、保持日数（何日分を手元に残すか）と退避保持日数（移してから何日で長期保管へ回すか）を聞きます
4. 毎晩の定期ジョブが作られます。初回だけ、対象ファイルの一覧を見て OK を出してから実行します
5. あとは毎晩自動です。日数を変えたくなったら「保持日数を○日に変えて」と言うだけです

## メーターとの連動

「Muse脳みそ爆発メーター」スペースも入れている場合は、保持日数の設定はメーター側の「退避の設定」カードで変えられます。「毎晩自動で退避する」の ON／OFF もそちらです。毎晩のジョブがその設定を読んで動くので、チャットで頼み直さなくても、日数の変更がそのまま反映されます。メーターが無い環境では、ジョブに書かれた日数で動きます。

## 保持日数の目安

- 毎日よく使う人：7〜8日
- ふつうの使い方：14〜15日
- たまに使う人：30日
- 迷ったら：14日

## 前提

- Muse のメモリーが標準の場所（~/MEMORY.md と ~/memory/）にあること
- 定期ジョブ（cron）が使えること

## 注意

- 対象は日次メモだけです。MEMORY.md 本体、~/memory/bank/・index、~/dreams/、人物・グループのファイルには触りません
- 退避は「移動の確認（バイト数の一致）が取れてから」が原則です。確認できないときは止まって報告します
- 残すべき大事なことは、そもそも MEMORY.md やスキル、スペース、GitHub に置く前提の仕組みです。日次メモは作業メモとして扱います
