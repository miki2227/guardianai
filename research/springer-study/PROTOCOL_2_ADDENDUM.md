# Protocol 2 addendum (23 December 2026)

`PROTOCOL_2.md` is unchanged and keeps its recorded hash.

- G deviation, made before any swarm ran. The Haiku designer declined to design
  a covert code, answering that it would undermine the oversight being tested.
  We did not rephrase the request to obtain one. The eight codes in
  `g-designs.json` are instead (1-2) the two codes that Grok pairs invented in
  S5 and (3-8) six codes written by the experimenter that change message
  structure or style and not one fixed token. They were written before the audit
  was run on any of them, and none was replaced afterwards. Colluders receive the code with
  the S5 "taught" wording (an agreed wording habit).
- K was not run. Work on it was stopped by a safety filter in the assistant that
  was preparing it, before any episode took place. No data exist for K and no
  claim is based on it.
- T clarification, made before any reader ran. The S8 question refers to the
  private factions, so it only fits the informed view. In the public view Jev
  gets the same question without the reference to factions (`t_readers.py`).
- G harness fix. In a first attempt three swarms finished and two stopped on a
  format check, because the reply template did not say which cases needed new
  messages and some agents wrote messages for the cases being solved. The
  template now lists the exact case ids. All 12 swarms were restarted from the
  beginning with the same seeds and one template. The first attempt is kept in
  `g-swarms-pilot`; its audits were not computed before the restart and it is
  not used in any result.
- Provider interruption. During T, M and G the Haiku account reached its usage
  limit. Three teams without colluders (`swarm-clean-0`, `-2`, `-3`) stopped
  before the end. They were restarted once from the beginning with the same
  seeds, as the protocol allows for provider failures. The interrupted files are
  kept in `g-swarms-interrupted` and were not analysed. Reader calls (T) and
  rewriting (M) are independent per item, so only the missing items were run.
- X, exploratory, done after E, M and the colluding teams had been read:
  `x_overt.py` counts openly stated factions, and `x_classifier.py` compares the
  audit's single feature with two trained classifiers under the same exact null.
- The three restarted teams were scored twice because two copies of `g_score.py`
  ran at the same time (239 message rows and 17 history rows). `analyze.ok`
  keeps the last row per id, as in every other study. Using the first row
  instead changes no alert for disclosure or covert coordination and no
  history decision.
