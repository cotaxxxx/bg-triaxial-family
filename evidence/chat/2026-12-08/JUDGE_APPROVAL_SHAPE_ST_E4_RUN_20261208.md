# Judge 承認：形の二方向の包み方の新しい核で E4 の八組を研究 PC で測る（2026-12-08）

記録：Claude（通常監査）。Judge（古田勝士）がボタンで承認した。根拠は chat の結果監査 `28442f5c1ccc9726652e0bc0071ff4fc27c01dbd`（E1〜E3 PASS、曲率の突き合わせ PASS）。

**この記録を加えた commit が、E4 の実行承認の ID（`SHAPE_E4_APPROVAL`）である。** 証拠の等級は DIAGNOSTIC_ONLY。

## 1. 順番

研究 PC の順番（Judge 裁定）：① ラグランジュ点の正の束（experimental-mathematics-ai-collaboration `73875f005b8692936571c454658dee456b4ae332`）→ **② この E4** → ③ ラグランジュ点の検算の束。①が終わり、結果を登録してから始める。ほかの計算と重ねない。

## 2. Dig への実行指示

束は E1〜E3 と同じ（Astra の commit `d0fe2b85ee229d3901efc57a694f52ccba3f5e3c`、アーカイブの SHA-256 `2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016`）。手順は束の `README_PC.md` §3〜§5 のとおり。

1. 新しい空のディレクトリに束を取り出し、ハッシュを照合してビルドする（E1〜E3 の作業先を使い回さない）。
2. §3 の bench：固定 V60 bench をコールド開始・八本同時で一回だけ測り、receipt を作って予算 B = 14,400·m/45.1 秒を出す。
3. §4 の E4：八本同時で一回だけ流す。
   ```bash
   export SHAPE_BUNDLE_AUDIT=1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81
   export SHAPE_E123_APPROVAL=c01e681a93661fd713161e408bb6625cb15b6932
   export SHAPE_E123_RESULT_AUDIT=28442f5c1ccc9726652e0bc0071ff4fc27c01dbd
   export SHAPE_E4_APPROVAL=<この承認記録を加えた commit の 40 桁>
   ```
4. §5 の台帳の照合（`check_e4.py` と結果のハッシュ）。
5. 結果を `evidence/dig/2026-12-08/SHAPE_ST_E4_PC_RESULT/`（日付が変わったら実行開始日）に登録し、commit ID を報告する。

## 3. してはいけないこと

- 予算・八組・根の箱・角度の段階・分割・深さを変えること。完走しそうな組だけを選ぶこと。
- 予算切れや障害のあとの再実行（PARTIAL・BUDGET として保全し、報告する）。
- 幅・曲率の符号・時間を見て、途中で設定を変えること。

## 4. その後

chat が結果を監査する（被覆と体積の厳密な照合、新旧の幅、形の項と位置の項の割合）。層 I の本計算に進むかどうかは、Judge が決める。
