import Mathlib

namespace BornJanus

/-- Algebraic stationary force for the deck-even quartic potential
`B/2*Q^2 + C/4*Q^4`. -/
def quarticForce (B C Q : ℝ) : ℝ := B * Q + C * Q^3

/-- The stationarity polynomial factors into the symmetric branch and the
broken branch factor. -/
theorem quarticForce_factor (B C Q : ℝ) :
    quarticForce B C Q = Q * (B + C * Q^2) := by
  unfold quarticForce
  ring

/-- Every nonzero stationary point obeys the broken-branch equation
`B + C*Q^2 = 0`. -/
theorem nonzero_stationary_implies_broken_equation
    {B C Q : ℝ} (hQ : Q ≠ 0) (hstat : quarticForce B C Q = 0) :
    B + C * Q^2 = 0 := by
  rw [quarticForce_factor] at hstat
  exact (mul_eq_zero.mp hstat).resolve_left hQ

/-- Conversely, the broken-branch equation makes the quartic force vanish. -/
theorem broken_equation_implies_stationary
    {B C Q : ℝ} (h : B + C * Q^2 = 0) :
    quarticForce B C Q = 0 := by
  rw [quarticForce_factor, h]
  ring

/-- Algebraic potential Hessian for the quartic normal form. -/
def quarticHessian (B C Q : ℝ) : ℝ := B + 3 * C * Q^2

/-- On a broken stationary branch `C*Q^2 = -B`, the Hessian is `-2B`. -/
theorem broken_branch_hessian
    {B C Q : ℝ} (h : C * Q^2 = -B) :
    quarticHessian B C Q = -2 * B := by
  unfold quarticHessian
  linear_combination 3 * h

/-- A negative quadratic potential coefficient makes the broken-branch
Hessian positive whenever the branch relation holds. -/
theorem broken_branch_hessian_positive
    {B C Q : ℝ} (hB : B < 0) (h : C * Q^2 = -B) :
    quarticHessian B C Q > 0 := by
  rw [broken_branch_hessian h]
  linarith

/-- The symmetric point has Hessian exactly `B`. -/
theorem symmetric_hessian (B C : ℝ) : quarticHessian B C 0 = B := by
  simp [quarticHessian]

/-- Algebraic Hamilton-equation kernel: if `qdot=A*P`, `pdot=-B*Q` and
`qddot=A*pdot`, then `qddot=-A*B*Q`. -/
theorem positive_kinetic_negative_potential_linear_growth_equation
    {A B Q P qdot pdot qddot : ℝ}
    (hqdot : qdot = A * P)
    (hpdot : pdot = -B * Q)
    (hqddot : qddot = A * pdot) :
    qddot = -(A * B) * Q := by
  rw [hqddot, hpdot]
  ring

/-- The endpoint readout may remain a regular odd graph of the already
existing parent odd coordinate. -/
def oddEndpoint (a1 a3 Q : ℝ) : ℝ := a1 * Q + a3 * Q^3

/-- Cubic odd endpoint reconstruction is deck odd. -/
theorem oddEndpoint_deck (a1 a3 Q : ℝ) :
    oddEndpoint a1 a3 (-Q) = - oddEndpoint a1 a3 Q := by
  unfold oddEndpoint
  ring

/-- Opposite parent broken states are therefore mapped to opposite soldering
endpoints without adding a second coordinate. -/
theorem opposite_parent_states_opposite_endpoints (a1 a3 Q : ℝ) :
    oddEndpoint a1 a3 (-Q) + oddEndpoint a1 a3 Q = 0 := by
  rw [oddEndpoint_deck]
  ring

end BornJanus
