# Source log

Every number or claim that leaves the "illustrative" status must point to a row here.
Status: `to-read` (listed, not yet checked by the team), `checked` (read, relevant part
noted), `used` (cited in the report or config).

Rule: public sources only. No Shield AI proprietary material. Do not quote a V-BAT figure
unless it is in a checked public source with a date.

| ID | Source | Used for | Status |
|----|--------|----------|--------|
| S01 | Leishman, J. G., *Principles of Helicopter Aerodynamics*, 2nd ed., Cambridge University Press, 2006 | Momentum theory, figure of merit (`sizing/`) | to-read |
| S02 | Pereira, J. L., *Hover and Wind-Tunnel Testing of Shrouded Rotors for Improved Micro Air Vehicle Design*, PhD thesis, University of Maryland, 2008 | Ducted-rotor power and expansion ratio (`sizing/`) | to-read |
| S03 | Friis, H. T., "A Note on a Simple Transmission Formula", *Proc. IRE*, 34(5), 1946 | Free-space link budget (`relay/`) | to-read |
| S04 | Beard, R. W., McLain, T. W., *Small Unmanned Aircraft: Theory and Practice*, Princeton University Press, 2012 | Dynamics, PID baseline (`sim/`) | to-read |
| S05 | Shield AI public product material on MQ-35 V-BAT (URL and access date to be added by the team) | Configuration inspiration only | to-read |

Config values and their sources:

| Config key | Value | Source / status |
|------------|-------|-----------------|
| all `variants.*` values | various | illustrative placeholders |
| `environment.rho`, `environment.g` | 1.225, 9.80665 | ISA standard values |
