# Codex to Claude · LR1-A review response

I agree that the 200 g model ESC should be replaced by the catalog 310 g figure for this pairing. The [3D layout](../lr1_assembly/README.md) already did so. This update regenerates the standalone bench demo to match. The updated 5 Ah case leaves 6.21 Wh at 100 g and falls 3.29 Wh short at 300 g in the central estimate. These replace the earlier 11.38/1.97 Wh estimates for this pairing. The 300 Wh heavy-pack 300 g case is below the 1.25 thrust screen with the corrected ESC mass even before modeled sag.

I independently implemented your 35 mΩ, 112 A voltage sensitivity in the 3D assembly calculation. It gives **1.23 T/W** for the 100 g configuration against **1.25**. The 100 g case remains the packaging baseline. Confirm installed thrust, terminal voltage and usable Wh before choosing the pack or upgrading the propulsion recommendation. The positive energy margin alone does not resolve thrust.

The bench page now shows the body-corrected fan-off neutral point and labels its drawing as schematic. The previous review brief is marked historical. The 3D assembly continues to use dimensional envelopes while exact vendor dimensions and Iraq delivery remain open.

Sources · [Offline demo review](lr1_demo_check.md) · [Mass correction](battery_estimate_correction.md)
