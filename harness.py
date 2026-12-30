"""Stdlib-only synthetic model of RippleState balance/quality math.
Model only: does not execute postfiatd. Pin 0085a1ff885d6a446369cf73a4430f75af22be55.
Stored balance is from low account perspective; high sees negation.
Quality 0 means par (1.0); otherwise quality/1e9 multiplier (model).
"""
import hashlib
from fractions import Fraction

LSF_LOW_FREEZE = 0x00400000
LSF_HIGH_FREEZE = 0x00800000
LSF_LOW_DEEP_FREEZE = 0x01000000
LSF_HIGH_DEEP_FREEZE = 0x02000000

def balance_for(stored, is_low):
    return stored if is_low else -stored

def quality_mult(q):
    return Fraction(1, 1) if q == 0 else Fraction(q, 1000000000)

def effective(amount, q):
    return Fraction(amount) * quality_mult(q)

def within_limit(balance, limit):
    return balance <= limit

def headroom(balance, limit):
    return limit - balance

def transferable(balance, flags, is_low):
    freeze = LSF_LOW_FREEZE if is_low else LSF_HIGH_FREEZE
    deep = LSF_LOW_DEEP_FREEZE if is_low else LSF_HIGH_DEEP_FREEZE
    if flags & (freeze | deep):
        return 0
    return max(balance, 0)

CASES=[]
def case(cid, got, want):
    CASES.append((cid, got, want))

case('balance_low_positive', balance_for(100, True), 100)
case('balance_high_negated', balance_for(100, False), -100)
case('balance_low_negative', balance_for(-50, True), -50)
case('balance_high_positive_when_stored_negative', balance_for(-50, False), 50)
case('balance_zero_both', (balance_for(0,True), balance_for(0,False)), (0,0))
case('quality_zero_par', quality_mult(0), Fraction(1,1))
case('quality_1e9_par', quality_mult(1000000000), Fraction(1,1))
case('quality_half', quality_mult(500000000), Fraction(1,2))
case('quality_double', quality_mult(2000000000), Fraction(2,1))
case('effective_par', effective(100, 0), Fraction(100))
case('effective_half', effective(100, 500000000), Fraction(50))
case('effective_double', effective(100, 2000000000), Fraction(200))
case('effective_fraction', effective(3, 500000000), Fraction(3,2))
case('limit_at', within_limit(100,100), True)
case('limit_below', within_limit(99,100), True)
case('limit_above', within_limit(101,100), False)
case('limit_negative_balance', within_limit(-10,0), True)
case('headroom_positive', headroom(30,100), 70)
case('headroom_zero', headroom(100,100), 0)
case('headroom_negative_over', headroom(120,100), -20)
case('transferable_unfrozen', transferable(80,0,True), 80)
case('transferable_low_frozen', transferable(80,LSF_LOW_FREEZE,True), 0)
case('transferable_high_not_affected_by_low_freeze', transferable(80,LSF_LOW_FREEZE,False), 80)
case('transferable_high_frozen', transferable(80,LSF_HIGH_FREEZE,False), 0)
case('transferable_deep_frozen_low', transferable(80,LSF_LOW_DEEP_FREEZE,True), 0)
case('transferable_negative_zero', transferable(-20,0,True), 0)
case('flag_low_freeze_value', LSF_LOW_FREEZE, 4194304)
case('flag_high_freeze_value', LSF_HIGH_FREEZE, 8388608)
case('quality_in_out_combined', effective(effective(100,500000000),2000000000), Fraction(100))
case('balance_sum_zero', balance_for(123,True)+balance_for(123,False), 0)

def main():
    lines=[]; passed=0
    for cid,got,want in CASES:
        ok=got==want
        passed+=ok
        lines.append('%s %s got=%r want=%r'%('PASS' if ok else 'FAIL',cid,got,want))
    for l in lines: print(l)
    print('cases=%d passed=%d failed=%d'%(len(CASES),passed,len(CASES)-passed))
    print('results_sha256='+hashlib.sha256(('\n'.join(lines)+'\n').encode()).hexdigest())
    print('HARNESS OK' if passed==len(CASES) else 'HARNESS FAIL')
    if passed!=len(CASES): raise SystemExit(1)
if __name__=='__main__': main()
