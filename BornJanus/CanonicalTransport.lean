import Mathlib

namespace BornJanus

/-- Abstract kernel-level form of the statement used by the projective
transvection argument: any map preserving the bracket transports a closure
identity exactly.  This deliberately does not assert that a concrete map is
canonical; that is a separate hypothesis. -/
theorem bracket_automorphism_transports_closure
    {X : Type*} (bracket : X → X → X) (U : X → X)
    (hU : ∀ a b, bracket (U a) (U b) = U (bracket a b))
    (a b rhs : X) (hclose : bracket a b = rhs) :
    bracket (U a) (U b) = U rhs := by
  rw [hU, hclose]

/-- If a bracket residual is exactly zero and the automorphism fixes zero,
then the transported residual is also exactly zero. -/
theorem bracket_automorphism_preserves_zero_residual
    {X : Type*} [Zero X] (bracket : X → X → X) (U : X → X)
    (hU : ∀ a b, bracket (U a) (U b) = U (bracket a b))
    (hU0 : U 0 = 0) (a b : X) (hzero : bracket a b = 0) :
    bracket (U a) (U b) = 0 := by
  rw [hU, hzero, hU0]

/-- Transporting both sides of an algebra relation cannot create an anomaly.
This is the finite algebraic core behind the statement that a complete
canonical transvection must transform constraints and their structure-side
representative together. -/
theorem complete_transport_has_no_new_algebra_defect
    {X : Type*} (bracket : X → X → X) (U : X → X)
    (hU : ∀ a b, bracket (U a) (U b) = U (bracket a b))
    (C₁ C₂ D : X) (hHDA : bracket C₁ C₂ = D) :
    bracket (U C₁) (U C₂) = U D := by
  exact bracket_automorphism_transports_closure bracket U hU C₁ C₂ D hHDA

/-- A bijective relabelling cannot turn two distinct elements into the same
one.  This is the elementary injectivity part of the canonical-equivalence
warning: a fully transported theory is isomorphic rather than a new algebraic
system. -/
theorem injective_transport_preserves_distinctness
    {X : Type*} (U : X → X) (hU : Function.Injective U)
    {a b : X} (hab : a ≠ b) : U a ≠ U b := by
  exact fun h => hab (hU h)

end BornJanus
