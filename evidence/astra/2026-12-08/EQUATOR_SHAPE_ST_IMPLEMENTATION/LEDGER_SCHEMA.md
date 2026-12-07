# 台帳の欄と意味

全て DIAGNOSTIC_ONLY。値の欠損は `null` と理由を残す。数学的に零である零幅の変位項と、未測定の積分を区別する。二進端点は `["整数仮数", 指数]`、区間はその端点の対。値は仮数×2^指数であり、十進への丸め戻しを照合に使わない。

## 箱・角度段階の記録

E4 は各組の `r2.jsonl`、E1–E3 は各ケースの段階記録に保存する。

| 要求 | 欄 |
|---|---|
| 同一の箱・段階 | `case_id` / `id`, `box`, E4 の `path`, `depth`, `panels` |
| 四隅 | `shape_st.C_ij.00/01/10/11.interval` と `status`。`integrals` の `same_as` が再利用を示す |
| 二つの曲率 | `shape_st.K_s`, `shape_st.K_t`。`domain="S x {m}"`。零幅方向は `NOT_APPLICABLE_ZERO_WIDTH` |
| 式 (5) の二方向 | `shape_st.eq5_s_width`, `eq5_t_width`。上向きの二進幅 |
| 式 (5) の合計 | `corner_hull_width`, `eq5_bound_exact`, `eq5_bound_width_up`。有理合計は最後の式 (3) の外向き丸め前の比較指標 |
| 式 (3) | `shape_interval`, `position_interval`, `eq3_interval` と `eq3_shape_width`, `eq3_width` |
| 旧中心式 | `old_center_interval`, `old_center_width`; `R2.parameter_terms`, `parameter_widths`, `angle_width` |
| 直接式との交差後 | `shape_after_direct_width`, `old_center_after_direct_width` |
| 直接式・偶関数式との交差後 | `shape_after_direct_even_width`, `old_center_after_direct_even_width` |
| 段階間の交差後 | `new_cumulative_width`, `old_cumulative_width`。採用区間は行の `interval` |
| 位置三方向 | `shape_st.position_terms` と `position_widths` の `q1`, `q2`, `a` |
| 零幅 | `shape_st.flags.zero_width_axes` |
| 曲率の零交差 | `curvature_crosses_zero` は lo<0<hi、`curvature_contains_zero` は lo≤0≤hi。未計算は null |
| 特異 Hessian | `singular_lower_hessian`, `singular_upper_hessian`。`extrema` に有理係数、行列式、候補点・値、極値 |
| 未完 | `evaluation=MISSING_PARTIAL`, `shape_st.status`, 各未取得欄、完了済み積分、途中の生出力・エラー |
| 接触 | `contact=true`, `shape_st.status=NOT_APPLICABLE_CONTACT`, D の rho/eta/delta/cap/outer |
| 非正値の別包囲 | `nonpositive_witness.source` と `.interval`。旧中心式で採用包囲を狭めず、現行の NONPOSITIVE 停止を維持 |

`extrema` は MPFR から渡された有限端点を正確な有理数として扱う。四隅・四辺・正則な内部の停留点を評価する。特異な場合は零空間に沿って境界へ同じ値を移せるため、境界候補で足りる。

## 角度の計数と時間

各実積分の C 出力は累積 `panel_calls`, `integrand_calls`, `integrand_wall_ns`, `integrand_cpu_ns`, `process_cpu_ns` を返す。1 パネル公式は 7 回の被積分関数呼出しであり、ランナーが `integrand_calls=7*panel_calls` を検査する。既存の `grids`, `legacy_outer`, `outer`, `coarse_2R_sum`, `composite_2R_sum` も保持する。

段階を再開した差分は `new_panel_calls`, `new_gauss_nodes`, `new_integrand_calls`, `new_wall_ns`, `new_cpu_ns`, `new_integrand_wall_ns`, `new_integrand_cpu_ns`。`new_wall_ns` は当該積分を進めている Python 側の待機を含む実時間で、他の積分のための段階休止は含めない。C の `integrand_wall_ns` は被積分関数の呼出し内の実時間の和。平均は有理文字列として保存する。C 計測のオーバーヘッドも実際の壁時計予算の内側にある。

箱・段階の `timing` は壁時計秒・CPU 秒・換算秒と、`curvature_*` の別集計を保存する。曲率には K_s/K_t だけを含め、別名の再利用を二重計数しない。完全な段階の CPU は Python のプロセス CPU と核の取得済み段階 CPU の和。組全体の CPU は子プロセス回収後の OS の rusage である。

途中中断では、未完の総量を `null` とし、`observed_completed_*` に完了済み記録から得た部分だけを残す。未着手に対する観測済み量 0 は「全計算の時間が 0」の意味ではない。`unfinished_work_missing` と理由を必ず合わせて読む。

## 葉・体積・状態

`partition.jsonl` が分割・葉の原本。これを固定 DFS 順に再生して `leaves.jsonl`, `pending.jsonl` を作る。`summary.json` の `positive_lower_bound_boxes` は最終正値葉の数、`covered_volume`, `pending_volume`, `root_volume` は五有理幅の積による厳密な有理文字列である。指定八根は球内部なので、この箱測度がそのまま計算対象の測度であり、被覆と未処理の体積和が根の体積に一致する。

`COVERED`, `BUDGET`, `UNRESOLVED`, `NONPOSITIVE`, `INCONSISTENT`, `PARTIAL` の六状態を保持する。幅の改善、曲率符号、計測時間は分割軸・角度段階・合否・予算の変更に使わない。
