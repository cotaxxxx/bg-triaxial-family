# GeoEnclosure 0.5

    problem = spheroid centre second derivative A_ax
    formula = A_ax(λ)（軸の向き X=μ², ℓ=λ²）= Σ_k w_k f(μ_k,λ) + [−E,E]，f = 2R(τ)X(q−1)² + 2S(τ)(q−X(3q²−4q+2))，q=ℓ/a，a=1−μ²+λ²μ²，τ=(λ−1/λ)²μ²(1−μ²)，S=∫₀¹ds/(1+τs²)=atan(√τ)/√τ，R=∫₀¹s²ds/(1+τs²)=(1−S)/τ。μ_k, w_k は 80 点 Gauss-Legendre の正の節点と重み。E_A=205609/18446744073709551616, E_dA=14361/562949953421312。変形と誤差の補題は REGISTRATION.md。
    axis 0 = λ [5/16,1]
    claim = λ ∈ [5/16, 1] での A_ax の零点の個数（単純零点）と、その窓
    boundaries = 両端を含む。箱の端と窓の端では A の符号が狭義。箱の面に零点が来たら未決
    singularities = θ=0（λ=1）の 0/0 は、S と R の級数（剰余つき）で受ける。除外しない
    excluded = なし
    undecided_codes = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 1 / 15
    limits = isolate: max_depth=12, max_evals=400, tighten=60; 外側の深さ 3; 一つの問題での関数評価の合計 1200
    backend = arb
    ledger_sha256 = 86542b33f514e9e55197b7441a5b9a77f1ffd7df178a59e0a6fae683fa34ca3c

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 1 | 1 | 11/16 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 1 | 1 | 11/16 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 1 11/16 1 roots=1
