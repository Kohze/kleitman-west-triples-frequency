import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace TripleFrequency

noncomputable def C (x : ℝ) : ℝ := x*(x-1)/2

theorem shiftBudget (B z h T s : ℝ) (hb : 0 ≤ B) (hh : 0 ≤ h)
    (ht : h+2 ≤ T) (hz : (T-1)*h+1 ≤ z) (hs : T*B+z-C h ≤ s) :
    B*(h+2)+C (h+2) ≤ s := by
  unfold C at *
  linarith only [hs,hz,mul_le_mul_of_nonneg_right ht hb,
    mul_le_mul_of_nonneg_right ht hh]

theorem capacity (B j : ℝ) :
    (j-1)*(B+j-2)-C (j-1) = B*(j-1)+C (j-1) := by unfold C; ring

theorem oppositePositions (l r i k : ℝ) (hs : r ≤ l) (hi : 2*i ≤ k) :
    2*(i*l+(k-i)*r) ≤ k*(l+r) := by
  linarith only [mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hs)]

theorem absorption (A D j t p z : ℝ)
    (hp : 2*p ≤ (j-2)*t) (hD : D ≤ z+2*p) (hA : j*t+z+p ≤ A) :
    2*(2*t+D)+(j-2)*t ≤ 2*A := by
  linarith only [hp,hD,hA]

theorem strictCost (j t : ℝ) (hj : 2 < j) (ht : 0 < t) :
    0 < (j-2)*t := mul_pos (sub_pos.mpr hj) ht

theorem twoSlots (B : ℝ) : 2*B+C 2+(B-1)=3*B := by unfold C; ring

theorem plusExpansion (B x : ℝ) :
    2*(x*C B+C x*(2*B+x-1))=
    B^2*x+2*B*x^2+x^3-3*B*x-2*x^2+x := by
  unfold C
  ring

theorem minusExpansion (B x : ℝ) :
    2*(x*C B+C x*(B-x+1))=
    B^2*x+B*x^2-x^3-2*B*x+2*x^2-x := by
  unfold C
  ring

theorem roundedPlus (B x : ℝ) :
    B^2*(B*(x-1))+2*B*(B*(x-1))^2+(B*(x-1))^3 = B^3*(x^3-x^2) := by ring

theorem roundedMinus (B x : ℝ) :
    B^2*(B*(1-x))+B*(B*(1-x))^2-(B*(1-x))^3 = B^3*(1-2*x^2+x^3) := by ring

theorem phaseBound (x : ℝ) : x*(1-x) ≤ 1/4 := by
  linarith only [sq_nonneg (x-1/2)]

theorem phaseChange (x : ℝ) : 4*x*(1-x)=1-(1-2*x)^2 := by ring

theorem scaling (r : ℝ) : (r-1)-1/3+1=r-1/3 := by ring

end TripleFrequency

#print axioms TripleFrequency.shiftBudget
#print axioms TripleFrequency.capacity
#print axioms TripleFrequency.oppositePositions
#print axioms TripleFrequency.absorption
#print axioms TripleFrequency.strictCost
#print axioms TripleFrequency.twoSlots
#print axioms TripleFrequency.plusExpansion
#print axioms TripleFrequency.minusExpansion
#print axioms TripleFrequency.roundedPlus
#print axioms TripleFrequency.roundedMinus
#print axioms TripleFrequency.phaseBound
#print axioms TripleFrequency.phaseChange
#print axioms TripleFrequency.scaling
