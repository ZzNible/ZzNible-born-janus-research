import Mathlib

namespace BornJanus

/-- If a solution set is invariant under the deck `k ↦ -k` and has a unique
solution, every solution at a deck-fixed parent state must lie at `k = 0`. -/
theorem deck_invariant_unique_solution_is_zero
    (Sol : ℝ → Prop)
    (hdeck : ∀ k, Sol k → Sol (-k))
    (huniq : ∀ x y, Sol x → Sol y → x = y)
    {k : ℝ} (hk : Sol k) : k = 0 := by
  have hneg : Sol (-k) := hdeck k hk
  have hfix : k = -k := huniq k (-k) hk hneg
  linarith

/-- A nonzero deck-related solution necessarily has a distinct partner. -/
theorem nonzero_deck_solution_has_distinct_partner
    (Sol : ℝ → Prop)
    (hdeck : ∀ k, Sol k → Sol (-k))
    {k : ℝ} (hk : Sol k) (hk0 : k ≠ 0) :
    Sol (-k) ∧ (-k ≠ k) := by
  constructor
  · exact hdeck k hk
  · intro h
    apply hk0
    linarith

/-- Hence a deck-invariant solution set containing a nonzero point cannot be
singleton/unique. -/
theorem nonzero_deck_solution_refutes_uniqueness
    (Sol : ℝ → Prop)
    (hdeck : ∀ k, Sol k → Sol (-k))
    {k : ℝ} (hk : Sol k) (hk0 : k ≠ 0) :
    ¬ (∀ x y, Sol x → Sol y → x = y) := by
  intro huniq
  exact hk0 (deck_invariant_unique_solution_is_zero Sol hdeck huniq hk)

/-- Scalar pitchfork toy selector used only as a normal-form benchmark. -/
def pitchforkPhi (lambda k : ℝ) : ℝ := k * (k^2 - lambda)

/-- The toy selector is odd in the deck coordinate. -/
theorem pitchfork_deck_odd (lambda k : ℝ) :
    pitchforkPhi lambda (-k) = - pitchforkPhi lambda k := by
  unfold pitchforkPhi
  ring

/-- Therefore its zero set is deck invariant. -/
theorem pitchfork_zero_deck_invariant
    {lambda k : ℝ} (h : pitchforkPhi lambda k = 0) :
    pitchforkPhi lambda (-k) = 0 := by
  rw [pitchfork_deck_odd, h]
  ring

/-- At the critical control value, the toy selector reduces algebraically to
`k^3`. -/
theorem pitchfork_at_critical (k : ℝ) :
    pitchforkPhi 0 k = k^3 := by
  unfold pitchforkPhi
  ring

/-- The critical toy equation has the unique real set-theoretic solution
`k = 0`, despite its vanishing linearization there. -/
theorem pitchfork_critical_zero_unique {k : ℝ}
    (h : pitchforkPhi 0 k = 0) : k = 0 := by
  rw [pitchfork_at_critical] at h
  by_contra hk
  exact pow_ne_zero 3 hk h

/-- Algebraic derivative of the toy normal form with respect to `k`. -/
def pitchforkDk (lambda k : ℝ) : ℝ := 3 * k^2 - lambda

/-- The linearized selector vanishes at the critical symmetric point. -/
theorem pitchfork_critical_rank_loss : pitchforkDk 0 0 = 0 := by
  norm_num [pitchforkDk]

/-- On a broken root satisfying `k^2 = lambda`, the toy selector's
linearized coefficient is `2*lambda`. -/
theorem pitchfork_broken_branch_linearization
    {lambda k : ℝ} (h : k^2 = lambda) :
    pitchforkDk lambda k = 2 * lambda := by
  unfold pitchforkDk
  rw [h]
  ring

/-- If the broken branch has positive control parameter, its linearized
selector is regular in the scalar toy model. -/
theorem pitchfork_broken_branch_regular
    {lambda k : ℝ} (hlambda : lambda > 0) (h : k^2 = lambda) :
    pitchforkDk lambda k ≠ 0 := by
  rw [pitchfork_broken_branch_linearization h]
  positivity

/-- Algebraic kernel of the C1 crossing obstruction. -/
theorem broken_branch_tangent_at_symmetric_point
    {k dk dLambda : ℝ}
    (hk : k = 0) (hchain : dLambda = 2 * k * dk) :
    dLambda = 0 := by
  rw [hk] at hchain
  simpa using hchain

/-- Contrapositive form of the C1 crossing obstruction. -/
theorem transverse_control_excludes_smooth_broken_crossing
    {k dk dLambda : ℝ}
    (hk : k = 0) (hdLambda : dLambda ≠ 0) :
    dLambda ≠ 2 * k * dk := by
  intro hchain
  exact hdLambda (broken_branch_tangent_at_symmetric_point hk hchain)

/-- Regular deck-odd reconstruction from an already existing parent odd
coordinate.  This is the elementary escape from the over-broad claim that
endpoint asymmetry itself must bifurcate. -/
def regularOddReadout (c x : ℝ) : ℝ := c * x

/-- The regular parent readout is deck odd. -/
theorem regularOddReadout_deck (c x : ℝ) :
    regularOddReadout c (-x) = - regularOddReadout c x := by
  unfold regularOddReadout
  ring

/-- It vanishes at the deck-fixed parent point. -/
theorem regularOddReadout_at_fixed_point (c : ℝ) :
    regularOddReadout c 0 = 0 := by
  simp [regularOddReadout]

/-- But it is nonzero away from the fixed parent locus whenever its linear
coefficient and the parent odd coordinate are nonzero. -/
theorem regularOddReadout_nonzero
    {c x : ℝ} (hc : c ≠ 0) (hx : x ≠ 0) :
    regularOddReadout c x ≠ 0 := by
  exact mul_ne_zero hc hx

/-- A graph equation `k-c*x=0` has a unique endpoint `k=c*x`; no branch
singularity is required when the parent odd coordinate itself moves. -/
theorem regular_graph_unique_endpoint
    {c x k : ℝ} (h : k - c * x = 0) :
    k = regularOddReadout c x := by
  unfold regularOddReadout
  linarith

/-- The scalar algebraic shadow of `D_k (k-c*x)=1`: finite changes in `k`
enter the graph equation with coefficient one. -/
theorem regular_graph_k_increment (c x k dk : ℝ) :
    ((k + dk) - c * x) - (k - c * x) = dk := by
  ring

end BornJanus
