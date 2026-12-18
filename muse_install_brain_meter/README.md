---
type: readme
title: "muse_install_brain_meter（Muse脳みそ爆発メーター専用インストーラー）"
description: "Install only the Muse Brain Explosion Meter (an app-type space rebuilt from its spec document, using the bundled sample screenshots as the visual reference) plus the muse_memory_rotate skill and its nightly archiving job, from the downloaded and extracted skills_muse.ai repository ZIP. For people who want just the meter, not the full skill and space collection (that is muse_install_app)."
timestamp: 2026-12-15T10:22:24+09:00
---

# muse_install_brain_meter（Muse脳みそ爆発メーター専用インストーラー）

Museの「頭のぱんぱん具合」を爆発度（％）で見える化する **Muse脳みそ爆発メーターだけ** を、自分の環境にインストールするためのカスタムスキルです。

## 入るもの

1. アプリ型スペース「Muse脳みそ爆発メーター」（仕様書 `Muse脳みそ爆発メーター.md` から作り直し、見た目は同梱の見本スクリーンショット6枚に合わせます）
2. カスタムスキル `muse_memory_rotate`（日次メモの退避ローテーション）
3. 毎晩の自動退避の定期ジョブ（保持日数はインストール時に選べます）

スキル一式・スペース一式を全部入れたい場合は、muse_install_app を使ってください。こちらは「メーターだけ欲しい人」用です。

このセットは全体インストーラー `muse_install_app` にも含まれます。通常は全体インストーラーで全部入れて、好きなものを使ってください。この専用インストーラーは、すでに案内を受けた人や、このセットだけ入れたい人のために残しています。

## 前提

- リポジトリ（https://github.com/sinzy0925/skills_muse.ai）のZIPをダウンロードして展開済みであること
- 展開したフォルダに、仕様書・見本フォルダ・muse_memory_rotate フォルダが含まれていること

## 手順

1. 素材の確認と、インストール計画の提示（OKが出るまで何も作りません）
2. muse_memory_rotate の登録
3. 仕様書と見本スクリーンショットをもとにメーターを作成し、設定の初期値と初回計測（初期データ）まで入れて引き渡し
4. 保持日数を選んで、毎晩の自動退避を設定（初回は対象一覧を見てOKをもらってから実行）
5. 完了報告（初回の爆発度と内訳つき）

## 安心のための安全チェック

インストールの前に、Muse が入れるものの中身を読んで、外部への送信、パスワードなどの要求、削除、投稿・課金、個人情報の収集といった危ない動きが書かれていないかを確認し、結果を見せます。毎晩の自動退避（削除ではなく移動）のような意図した動きは、隠さず先に伝えて、同意を得てから設定します。「絶対に安全」の証明ではありませんが、入れる前に中身を確認してから決められます。

## 注意

- メーターに表示される数値は、インストールした人自身の環境を計測したものです。見本スクリーンショットの数字（作者の環境の値）は写しません
- 退避は削除ではなく、Museが直接読み込まない場所への移動です。退避した分を長期保管へ移すまでの日数も選べます（削除は一切しません）
- 保持日数は、後からメーターの「退避の設定」カードで変更できます
- スペースの公開リンクはこのスキルでは発行しません
