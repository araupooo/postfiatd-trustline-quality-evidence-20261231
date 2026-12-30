# Postfiatd RippleState balance and quality math

Upstream pin: `0085a1ff885d6a446369cf73a4430f75af22be55`. Synthetic stdlib model only; does not execute postfiatd. Distinct from TrustSet lifecycle: this pack covers stored balance sign, quality, limits, freeze transferability.

## Claims

1. Quality fields in TrustLine object: `src/libxrpl/protocol/TrustLine.cpp:102-105` reads sfLowQuality/sfHighQuality default 0 when absent.
2. Quality field IDs: `include/xrpl/protocol/detail/sfields.macro:84-89` sfLowLimit, sfHighLimit, sfLowQuality (UINT32,16), sfHighQuality (UINT32,17).
3. Ledger entry optional quality: `include/xrpl/protocol/detail/ledger_entries.macro:302-306` ltRIPPLE_STATE with optional sfLowQuality/sfHighQuality and default flags.
4. Quality selection by side: `src/xrpld/app/paths/detail/DirectStep.cpp:345-354` chooses sfHighQuality when src is low account else sfLowQuality, and limit similarly.
5. Balance sign (model): stored RippleState balance is from low account perspective; high account balance is negation; sum zero. Harness balance_for.
6. Quality multiplier (model): quality 0 = par 1.0; otherwise quality/1e9. Harness quality_mult/effective with exact Fractions.
7. Limit/headroom (model): balance <= limit, headroom = limit-balance.
8. Freeze transferability (model): low/high freeze and deep-freeze flags (0x00400000/0x00800000/0x01000000/0x02000000 model values) zero transferable for frozen side only; negative balance transferable 0.

## Limits
No live trustline, rippling path execution, or reserve accounting. Quality rounding in ledger STAmount arithmetic is approximated by exact Fraction model and labelled as such.
