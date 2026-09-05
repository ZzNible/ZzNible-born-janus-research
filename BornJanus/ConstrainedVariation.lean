import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.Analysis.Calculus.FDeriv.Comp

namespace BornJanus

open ContinuousLinearMap

variable {E F : Type*}
  [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- Finite/Banach-space version of the constrained-variation chain rule.
If `S : E × F → ℝ` is varied only along a graph `y = G x`, then the derivative of the
restricted functional is the derivative of `S ∘ (id,G)`. -/
theorem constrained_variation_chain_rule
    (S : E × F → ℝ) (G : E → F) (x : E)
    (hS : DifferentiableAt ℝ S (x, G x))
    (hG : DifferentiableAt ℝ G x) :
    fderiv ℝ (fun u : E => S (u, G u)) x
      = (fderiv ℝ S (x, G x)).comp
          ((ContinuousLinearMap.fst ℝ E F) +
            (ContinuousLinearMap.snd ℝ E F).comp (fderiv ℝ G x)) := by
  have hpair : DifferentiableAt ℝ (fun u : E => (u, G u)) x :=
    differentiableAt_id.prod hG
  rw [fderiv_comp x hS hpair]
  ext v
  simp

/-- Linearized special case: if `δy = -δx`, the restricted linear functional is the
sum of the `x` variation and the pulled-back `y` variation with a minus sign. -/
theorem anti_diagonal_linear_variation
    (Lx Ly : E →L[ℝ] ℝ) (v : E) :
    Lx v + Ly (-v) = (Lx - Ly) v := by
  simp

end BornJanus
