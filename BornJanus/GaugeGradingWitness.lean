import Mathlib

namespace BornJanus

open Filter
open scoped Topology

/-- A generic continuity lemma used to pass a punctured/sequence identity to zero.
The sequence is supplied explicitly so the statement does not hide any assumption
about how zero is approached. -/
theorem continuous_path_value_from_sequence
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f : ℝ → E) (v : E) (eps : ℕ → ℝ)
    (hf : ContinuousAt f 0)
    (heps : Tendsto eps atTop (𝓝 0))
    (hseq : ∀ n, f (eps n) = v) :
    f 0 = v := by
  have hlim0 : Tendsto (fun n => f (eps n)) atTop (𝓝 (f 0)) :=
    hf.tendsto.comp heps
  have hlimv : Tendsto (fun n => f (eps n)) atTop (𝓝 v) := by
    simpa only [hseq] using
      (tendsto_const_nhds : Tendsto (fun _ : ℕ => v) atTop (𝓝 v))
  exact tendsto_nhds_unique hlim0 hlimv

/-- If two continuous paths are exactly opposite along a sequence approaching zero,
their zero values are opposite as well. -/
theorem continuous_odd_relation_at_zero
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (fplus fminus : ℝ → E) (eps : ℕ → ℝ)
    (hfplus : ContinuousAt fplus 0)
    (hfminus : ContinuousAt fminus 0)
    (heps : Tendsto eps atTop (𝓝 0))
    (hodd : ∀ n, fminus (eps n) = -fplus (eps n)) :
    fminus 0 = -fplus 0 := by
  have hcont : ContinuousAt (fun t => fminus t + fplus t) 0 :=
    hfminus.add hfplus
  have hzero : fminus 0 + fplus 0 = 0 :=
    continuous_path_value_from_sequence
      (fun t => fminus t + fplus t) 0 eps hcont heps (by
        intro n
        rw [hodd n]
        simp)
  exact eq_neg_of_add_eq_zero_left hzero

/-- We only need the diagonal `xx,yy` plane of the symmetric tensor space for the
explicit TT witness `diag(1,-1,0)`. -/
abbrev DiagPlane := ℝ × ℝ

def exx : DiagPlane := (1, 0)
def eyy : DiagPlane := (0, 1)
def hTT : DiagPlane := (1, -1)

theorem hTT_eq_exx_sub_eyy : hTT = exx - eyy := by
  ext <;> simp [hTT, exx, eyy]

/-- A linear readout that fixes the two diagonal gauge-limit basis vectors also
fixes their TT difference. -/
theorem fixes_hTT_of_fixes_exx_eyy
    (A : DiagPlane →ₗ[ℝ] DiagPlane)
    (hxx : A exx = exx) (hyy : A eyy = eyy) :
    A hTT = hTT := by
  rw [hTT_eq_exx_sub_eyy, map_sub, hxx, hyy]

/-- Pure zero-momentum algebraic contradiction: two linear readouts cannot both
fix the gauge-limit `xx,yy` directions and simultaneously act with opposite sign
on the nonzero TT witness. -/
theorem gauge_even_tt_odd_no_go_at_zero
    (Aplus Aminus : DiagPlane →ₗ[ℝ] DiagPlane)
    (hp_xx : Aplus exx = exx) (hp_yy : Aplus eyy = eyy)
    (hm_xx : Aminus exx = exx) (hm_yy : Aminus eyy = eyy)
    (hodd : Aminus hTT = -Aplus hTT) :
    False := by
  have hp : Aplus hTT = hTT :=
    fixes_hTT_of_fixes_exx_eyy Aplus hp_xx hp_yy
  have hm : Aminus hTT = hTT :=
    fixes_hTT_of_fixes_exx_eyy Aminus hm_xx hm_yy
  rw [hm, hp] at hodd
  have hfirst : (1 : ℝ) = -1 := by
    simpa [hTT] using congrArg Prod.fst hodd
  norm_num at hfirst

/-- Witness-level formalization of the regular same-slice obstruction.

`gpx/gpy/gmx/gmy` represent the two readouts evaluated on the two diagonal
pure-gauge directions along nonzero momentum rays approaching `k=0`.
`tp/tm` represent the two readouts evaluated on the fixed TT witness along a
third ray.  All six paths share the same zero linearizations `Aplus,Aminus`.

Continuity extends gauge-evenness to zero, linearity fixes the TT difference at
zero, while continuity extends TT-oddness to zero.  The two conclusions are
incompatible. -/
theorem regular_gauge_even_tt_odd_witness_no_go
    (Aplus Aminus : DiagPlane →ₗ[ℝ] DiagPlane)
    (eps : ℕ → ℝ) (heps : Tendsto eps atTop (𝓝 0))
    (gpx gpy gmx gmy tp tm : ℝ → DiagPlane)
    (cgpx : ContinuousAt gpx 0) (cgpy : ContinuousAt gpy 0)
    (cgmx : ContinuousAt gmx 0) (cgmy : ContinuousAt gmy 0)
    (ctp : ContinuousAt tp 0) (ctm : ContinuousAt tm 0)
    (gpx0 : gpx 0 = Aplus exx) (gpy0 : gpy 0 = Aplus eyy)
    (gmx0 : gmx 0 = Aminus exx) (gmy0 : gmy 0 = Aminus eyy)
    (tp0 : tp 0 = Aplus hTT) (tm0 : tm 0 = Aminus hTT)
    (gpx_fix : ∀ n, gpx (eps n) = exx)
    (gpy_fix : ∀ n, gpy (eps n) = eyy)
    (gmx_fix : ∀ n, gmx (eps n) = exx)
    (gmy_fix : ∀ n, gmy (eps n) = eyy)
    (tt_odd : ∀ n, tm (eps n) = -tp (eps n)) :
    False := by
  have hp_xx_path : gpx 0 = exx :=
    continuous_path_value_from_sequence gpx exx eps cgpx heps gpx_fix
  have hp_yy_path : gpy 0 = eyy :=
    continuous_path_value_from_sequence gpy eyy eps cgpy heps gpy_fix
  have hm_xx_path : gmx 0 = exx :=
    continuous_path_value_from_sequence gmx exx eps cgmx heps gmx_fix
  have hm_yy_path : gmy 0 = eyy :=
    continuous_path_value_from_sequence gmy eyy eps cgmy heps gmy_fix

  have hp_xx : Aplus exx = exx := by
    rw [← gpx0]
    exact hp_xx_path
  have hp_yy : Aplus eyy = eyy := by
    rw [← gpy0]
    exact hp_yy_path
  have hm_xx : Aminus exx = exx := by
    rw [← gmx0]
    exact hm_xx_path
  have hm_yy : Aminus eyy = eyy := by
    rw [← gmy0]
    exact hm_yy_path

  have hodd_path : tm 0 = -tp 0 :=
    continuous_odd_relation_at_zero tp tm eps ctp ctm heps tt_odd
  have hodd0 : Aminus hTT = -Aplus hTT := by
    rw [← tm0, ← tp0]
    exact hodd_path

  exact gauge_even_tt_odd_no_go_at_zero
    Aplus Aminus hp_xx hp_yy hm_xx hm_yy hodd0

end BornJanus
