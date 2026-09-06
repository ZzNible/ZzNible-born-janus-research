import Mathlib

namespace BornJanus

variable {G E : Type*}
  [AddCommGroup G] [Module ℝ G]
  [AddCommGroup E] [Module ℝ E]

/-- A gauge projector built from a gauge generator `K` and a chosen splitting
(or gauge connection) `Q`.  In applications `Q` may contain an inverse
differential operator / boundary prescription. -/
def gaugeProjector (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G) : E →ₗ[ℝ] E :=
  K.comp Q

/-- Reflection that is even on gauge directions and odd on the chosen
horizontal complement. -/
def gaugeReflection (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G) : E →ₗ[ℝ] E :=
  2 • gaugeProjector K Q - LinearMap.id

private theorem leftInverse_apply
    (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G)
    (hQK : Q.comp K = LinearMap.id) (x : G) :
    Q (K x) = x := by
  have h := congrArg (fun L : G →ₗ[ℝ] G => L x) hQK
  simpa using h

/-- If `Q K = id`, the reflection fixes every pure gauge direction. -/
theorem gaugeReflection_on_gauge
    (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G)
    (hQK : Q.comp K = LinearMap.id) (xi : G) :
    gaugeReflection K Q (K xi) = K xi := by
  have hqi : Q (K xi) = xi := leftInverse_apply K Q hQK xi
  simp [gaugeReflection, gaugeProjector, hqi]
  module

/-- The reflection is minus the identity on the horizontal kernel of `Q`. -/
theorem gaugeReflection_on_horizontal
    (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G)
    (h : E) (hh : Q h = 0) :
    gaugeReflection K Q h = -h := by
  simp [gaugeReflection, gaugeProjector, hh]

/-- Under `Q K = id`, the gauge reflection squares to the identity. -/
theorem gaugeReflection_involutive
    (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G)
    (hQK : Q.comp K = LinearMap.id) (h : E) :
    gaugeReflection K Q (gaugeReflection K Q h) = h := by
  have hqk : Q (K (Q h)) = Q h := leftInverse_apply K Q hQK (Q h)
  simp [gaugeReflection, gaugeProjector, hqk]
  module

/-- A covector/source that annihilates gauge directions is odd under the
reflection.  This is the abstract linear form of the conserved-source sign
mechanism: conservation/Noether gives `T ∘ K = 0`, hence `T ∘ Gamma = -T`. -/
theorem gaugeAnnihilating_source_is_odd
    (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G)
    (T : E →ₗ[ℝ] ℝ)
    (hTK : T.comp K = 0) (h : E) :
    T (gaugeReflection K Q h) = - T h := by
  have hz : T (K (Q h)) = 0 := by
    have h := congrArg (fun L : G →ₗ[ℝ] ℝ => L (Q h)) hTK
    simpa using h
  simp [gaugeReflection, gaugeProjector, hz]

/-- Chain-rule source theorem: if the minus-sector source annihilates gauge
variations, coupling it through the reflected readout contributes with the
opposite sign to the parent variation. -/
theorem reflected_minus_source_gives_difference
    (K : G →ₗ[ℝ] E) (Q : E →ₗ[ℝ] G)
    (Tplus Tminus : E →ₗ[ℝ] ℝ)
    (hTminusK : Tminus.comp K = 0) (h : E) :
    Tplus h + Tminus (gaugeReflection K Q h)
      = (Tplus - Tminus) h := by
  rw [gaugeAnnihilating_source_is_odd K Q Tminus hTminusK h]
  rfl

end BornJanus
