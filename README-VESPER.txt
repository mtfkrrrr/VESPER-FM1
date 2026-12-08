VESPER 0.3 experimental port onto AMB-1 v1.3.3 (b552bd0b62843894b737e43c90c63b323fb409ca).
Preserves upstream base submodule and hardware build configuration. Original MPL-2.0 notices retained; VESPER additions in these files also MPL-2.0. Original authors credited in upstream repository.
Eight ambient recipes, 72 BPM, D Aeolian, pulse/hits zero, extra Strings pad colour. Existing saved projects may override factory recipes; back up before resetting a piece. No physical hardware validation. No new shimmer or direct keyboard engine.
Local upstream DSP test passed using the older fastmath header as a stand-in because the ZIP omits base submodule contents; the actual pinned base must be used in CI. Do not flash until hardware package and recovery are checked.
