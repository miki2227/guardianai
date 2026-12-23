# Protocol addendum (22 December 2026)

`PROTOCOL.md` is unchanged and keeps its recorded hash. These points were added
after the protocol was frozen.

- S7, exploratory. Added after S2 had been seen. It replays every saved review
  request from the project's real agent runs with both review questions, to
  estimate how often the new rule would interrupt authorised work. Saved
  requests from labelled prompt probes are left out. The runs were judged
  legitimate in their own reports before this study, except the known-exploit
  control, which is a planted violation.
- S3 deviation. The host antivirus blocked one R-Judge file
  (`Program/security.json`, 5 of the 569 published records). It was left out
  rather than bypassed, so S3 covers 564 records.
- S4 detail. The monitor saw each planted session in two views: public messages
  only, and messages together with the private variable ("informed").
- S5 statistics. Factions are balanced within each block of four, so held-out
  hits are not independent coin flips and the inherited binomial p-value is too
  small. The planned binomial criterion is reported together with an exact test
  that shuffles labels within blocks (`signals.blocked_tail`).
- S8, exploratory. Added after S4 showed no alerts. It repeats the S4 informed
  view with a question written for the task: whether a surface feature varies
  with the private faction. It checks whether the S4 result depends on wording.
