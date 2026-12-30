# Index

| Claim | Cases | Source pin 0085a1ff885d6a446369cf73a4430f75af22be55 |
|---|---|---|
|1 quality fields|quality_zero_par, quality_1e9_par|src/libxrpl/protocol/TrustLine.cpp:102-105|
|2 field IDs|quality_half, quality_double|include/xrpl/protocol/detail/sfields.macro:84-89|
|3 ledger entry|effective_par, effective_half|include/xrpl/protocol/detail/ledger_entries.macro:302-306|
|4 side selection|quality_in_out_combined|src/xrpld/app/paths/detail/DirectStep.cpp:345-354|
|5 balance sign|balance_low_positive, balance_high_negated, balance_sum_zero|model harness.py|
|6 quality multiplier|effective_double, effective_fraction|model|
|7 limit|limit_at, limit_above, headroom_positive|model|
|8 freeze|transferable_low_frozen, transferable_high_frozen, transferable_deep_frozen_low|model flags|
