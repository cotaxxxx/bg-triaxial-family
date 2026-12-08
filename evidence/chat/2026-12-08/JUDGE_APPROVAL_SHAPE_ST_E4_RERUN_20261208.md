# Judge 承認：E4 のやり直し（bench の起動の訂正）（2026-12-08）

記録：Claude（通常監査）。Judge（古田勝士）がボタンで承認した。

**この記録を加えた commit が、やり直しの E4 の実行承認の ID（`SHAPE_E4_APPROVAL`）である。** 先の承認 `7831894` は、この一回の実行については使い終わった。証拠の等級は DIAGNOSTIC_ONLY。

## 1. 何が起きたか（chat の確認）

- 登録 `2bf05698001fa898182d04f18e8e5077a8d4d345`（`evidence/dig/2026-12-08/SHAPE_ST_E4_PC_RESULT/`）：bench の八本が、起動から約 0.01 秒で終了コード 1。ログは八本とも同じで、`bench_v60.py` の `sys.argv[1]` がないという `IndexError`。
- E4 の本体は起動していない。bench の値も一つも取れていない。ビルド・入力の照合・ID は正常。
- 原因：`bench_v60.py` は、作業フォルダ（GER2）を引数に取る。11/26 の E4（`evidence/dig/2026-11-26/E4_PC_RESULT/E4_RESULT/bench/capture.json`）は
  `python -I -B <V60_PC_BUNDLE>/v60/bench_v60.py <V60_PC_BUNDLE>/GER2`（cwd は `<V60_PC_BUNDLE>`）で起動していた。束 `d0fe2b8` の `README_PC.md` §3 の例は、この引数を省いていた。
- chat の差分監査 `1de6b2f` は、手順書の起動例を前回の起動の記録と突き合わせておらず、この省略を見落とした。

## 2. 承認する範囲

測定は一つも始まっていないので、結果を見てのやり直しにはあたらない。次を一回だけ行う。

1. 新しい空の作業先に束を取り出す（先の作業先・ビルド・bench の出力は使い回さない）。
2. bench：**11/26 と同じ起動の形**で、コールド開始・八本同時で一回。
   ```bash
   python3 -B src/bench_e4.py capture --cwd "$V60_PC_BUNDLE" "$SHAPE_BENCH_DIR" -- \
     "$SHAPE_V60_PYTHON" -I -B "$V60_PC_BUNDLE/v60/bench_v60.py" "$V60_PC_BUNDLE/GER2"
   ```
   参照の端点（h33・w3）が 11/26 の記録とビット単位で一致することを確かめてから receipt を作る。一致しなければ止めて報告する。
3. 予算の計算、E4 の八組、台帳の照合は、先の承認 `7831894` §2 と束の手順書 §3〜§5 のとおり。変えるのは `SHAPE_E4_APPROVAL`（この承認の commit）だけ。
   ```bash
   export SHAPE_BUNDLE_AUDIT=1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81
   export SHAPE_E123_APPROVAL=c01e681a93661fd713161e408bb6625cb15b6932
   export SHAPE_E123_RESULT_AUDIT=28442f5c1ccc9726652e0bc0071ff4fc27c01dbd
   export SHAPE_E4_APPROVAL=<この承認記録を加えた commit の 40 桁>
   ```
4. 結果は `evidence/dig/2026-12-08/SHAPE_ST_E4_PC_RESULT_RUN2/`（先の登録は消さない）に登録し、commit ID を報告する。

## 3. 変えないもの・してはいけないこと

- 八組、根の箱、予算（各組 chat 作業機換算 14,400 秒）、角度の段階、分割、深さ、八本同時。
- bench が再び起動に失敗したら、流し直さずに保全して報告する。
- E4 が始まったあとの障害・予算切れでは、再実行しない。

## 4. 順番

この E4 が終わり、結果を登録してから、③（ラグランジュ点の検算の束、承認は experimental-mathematics-ai-collaboration `73875f0`）を始める。

## 5. 追記（同日 20:1x、Judge 裁定）：順番の変更

Dig は、先の E4 が bench で止まったあと、③（ラグランジュ点の検算の束）をすでに始めていた。Judge は順番を「③ → E4 のやり直し」に変えることを認めた。③は現在の一回を最後まで流し、結果を登録してから、この承認の E4 を始める。§4 はこの追記で置き換える。同時に流さないこと、ほかの条件は変わらない。この追記で `SHAPE_E4_APPROVAL` は変わらない（`aaa101106737ebf2e178c26aa8ae8f0a1ad4df72` のまま）。
