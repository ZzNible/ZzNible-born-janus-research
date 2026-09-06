import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Prod

namespace BornJanus

variable {E F : Type*}
  [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- Banach-space version of the constrained-variation chain rule.
If `S : E × F → ℝ` is varied only along a graph `y = G x`, then the derivative
of the restricted functional is the derivative of `S` composed with the tangent
map `(id, DG)`. -/
theorem constrained_variation_chain_rule
    (S : E × F → ℝ) (G : E → F) (x : E)
    (S' : (E × F) →L[ℝ] ℝ) (G' : E →L[ℝ] F)
    (hS : HasFDerivAt S S' (x, G x))
    (hG : HasFDerivAt G G' x) :
    HasFDerivAt (fun u : E => S (u, G u))
      (S'.comp ((ContinuousLinearMap.id ℝ E).prod G')) x := by
  exact hS.comp x ((hasFDerivAt_id x).prodMk hG)

/-- Linearized anti-diagonal special case.  If the allowed variation obeys
`δy = -δx`, then the restricted first variation is `Lx - Ly`. -/
theorem anti_diagonal_linear_variation
    (Lx Ly : E →L[ℝ] ℝ) (v : E) :
    Lx v + Ly (-v) = (Lx - Ly) v := by
  change Lx v + Ly (-v) = Lx v - Ly v
  simp [sub_eq_add_neg]

/-- A projected stationarity equation does not imply two independent Euler
components vanish.  The scalar witness `Eplus = Eminus = 1` has zero
anti-diagonal projection but neither component is zero. -/
theorem anti_diagonal_stationary_counterexample :
    ∃ Eplus Eminus : ℝ,
      Eplus - Eminus = 0 ∧ Eplus ≠ 0 ∧ Eminus ≠ 0 := by
  exact ⟨1, 1, by norm_num⟩

end BornJanus
