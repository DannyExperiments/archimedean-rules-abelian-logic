import Std

namespace AbelianRules

theorem cutoff (n : Nat) (p q c : Int)
    (h : 0 ≤ max ((n : Int) * p - q) c) :
    min q 0 ≤ (n : Int) * max p c := by
  have hn : 0 ≤ (n : Int) := Int.natCast_nonneg n
  by_cases hc : 0 ≤ c
  · have hm : 0 ≤ max p c := by omega
    have hp := Int.mul_nonneg hn hm
    omega
  · have hm : p ≤ max p c := by omega
    have hp := Int.mul_le_mul_of_nonneg_left hm hn
    omega

theorem noPositiveIntegerChain (a : Nat → Int)
    (positive : ∀ n, 0 < a n)
    (decreases : ∀ n, 2 * a (n + 1) ≤ a n) : False := by
  have h : ∀ n, a n + (n : Int) ≤ a 0 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have h₁ := positive (n + 1)
      have h₂ := decreases n
      omega
  have hbound := h ((a 0).toNat + 1)
  have hpositive := positive ((a 0).toNat + 1)
  have ha := positive 0
  omega

#print axioms cutoff
#print axioms noPositiveIntegerChain

end AbelianRules
