# GeoEnclosure 0.5

    problem = spheroid centre second derivative A_eq
    formula = A_eq(λ)（赤道の向き X=(1−μ²)/2, ℓ=1）= Σ_k w_k f(μ_k,λ) + [−E,E]，f = 2R(τ)X(q−1)² + 2S(τ)(q−X(3q²−4q+2))，q=ℓ/a，a=1−μ²+λ²μ²，τ=(λ−1/λ)²μ²(1−μ²)，S=∫₀¹ds/(1+τs²)=atan(√τ)/√τ，R=∫₀¹s²ds/(1+τs²)=(1−S)/τ。μ_k, w_k は 160 点 Gauss-Legendre の正の節点と重み。E_A=912333/9223372036854775808, E_dA=63087/562949953421312。変形と誤差の補題は REGISTRATION.md。
    axis 0 = λ [1,6]
    claim = λ ∈ [1, 6] での A_eq の零点の個数（単純零点）と、その窓
    boundaries = 両端を含む。箱の端と窓の端では A の符号が狭義。箱の面に零点が来たら未決
    singularities = θ=0（λ=1）の 0/0 は、S と R の級数（剰余つき）で受ける。除外しない
    excluded = なし
    undecided_codes = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 1 / 15
    limits = isolate: max_depth=12, max_evals=400, tighten=60; 外側の深さ 3; 一つの問題での関数評価の合計 1200
    backend = arb
    ledger_sha256 = 63cad07905c91ce5609b83ea2a8def281183c9b72a6a5f5bfc7e3cc2d96139c1

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 1 | 1 | 5 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 1 | 1 | 5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 1 5 1 roots=1
