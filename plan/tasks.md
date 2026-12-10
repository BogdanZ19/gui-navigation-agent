# Task list

Work from top to bottom and tick a task only when its "done when" line is true.
§ numbers point to sections of [project_plan.md](project_plan.md).

Sizes are guesses: **S** = up to half a day, **M** = 1–2 days, **L** = 3–5 days.

| Milestone | Due | Rough work |
|---|---|---|
| [M1 Scripted Notepad run](#m1-scripted-notepad-run) | 31 Dec 2026 | 9 days |
| [M2 Base agent](#m2-base-agent) | 31 Jan 2027 | 20 days |
| [M3 Selective agent](#m3-selective-agent) | 28 Feb 2027 | 13 days |
| [M4 Frozen benchmark](#m4-frozen-benchmark) | 31 Mar 2027 | 12 days |
| [M5 Results](#m5-results) | 30 Apr 2027 | 10 days |
| [M6 Thesis draft](#m6-thesis-draft) | 31 May 2027 | 14 days, 18 with the stretch item |
| [M7 Submission](#m7-submission) | June 2027 | 8 days |

There is no M0 here. Its work is moved to where it is first needed, in M1–M3.

If M3 is late, use the cuts at the end of §15: no stretch item, about 50 tasks, same four configurations.

## Decisions to make

| Decide | Before | Suggestion |
|---|---|---|
| **What counts as a wrong action?** The example task (§9.1) names one target, but the metrics in §10 need a right/wrong answer for every step. | 2.4 | Each task lists its allowed actions. Harmless ones (scroll, open a menu) are always allowed. Anything else is wrong. |
| **How are labels matched to what the agent does?** §9.1 uses step numbers, but the agent may reach the same point at step 1 or step 3. | 2.4 | Match on the action and target, for example "open Final report.pdf". |
| **Where do candidate scores come from?** Scores a model makes up about itself are often unreliable, and the uncertainty score depends on them. | 2.7 | The model picks from a numbered list of elements; use the probability it gives each number. |
| **Where does the model run?** A virtual machine usually cannot use the graphics card. | 2.2 | Model on the main system, agent in the virtual machine, connected over the local network. |

## Not code, do early

- [ ] **A.1 Check the rules** (S): ask the faculty or supervisor for the submission date, format and length.
  Done when they are written in the plan. *By 31 Dec.*
- [ ] **A.2 Find helpers** (S): one person to check labels (4.4) and 2–3 for the pilot (5.6).
  Done when they have agreed. *By 28 Feb.*

## Already done

- [x] Package, command line and tests
- [x] Read the active window
- [x] Real pixel coordinates on scaled monitors
- [x] Screenshot of the window in front

## M1 Scripted Notepad run

The program can see and control Notepad. No model yet.

- [x] **1.1 Core schemas** (S): add `UIElement`, `Observation`, `Action` and `StepResult` (§5.2) to `schemas/models.py`. Add the others when a task needs them.
  Done when each one can be saved to JSON and loaded back unchanged.
- [ ] **1.2 Kill switch** (S): a global hotkey and mouse-to-corner stop the agent. Comes before any input code.
  Done when either one stops a running loop before its next action.
- [x] **1.3 Read UI elements** (M): choose a UI Automation library and list a window's elements in `accessibility.py`.
  Done when Notepad's text area and menu buttons are listed, with positions that match the screenshot.
  Chose `uiautomation` for readable code. It reads one property at a time: 0.13 s for Notepad, 0.4 s for File Explorer, about 3× slower than a cached read with `comtypes`.
- [x] **1.4 Observer** (S): combine window, screenshot and elements into one `Observation`.
  Done when `gui-agent observe` saves one to `.artifacts`.
- [ ] **1.5 Allowed apps** (S): before every action, check that the window belongs to an allowed app.
  Done when an action aimed at any other app is refused and nothing is sent.
- [ ] **1.6 Mouse and keyboard** (M): click, double-click, type, hotkey and scroll in `input_control.py`.
  Done when all five work in Notepad, including typing accented letters.
- [ ] **1.7 Detect changes** (M): after an action, wait for the window to settle and compare before with after.
  Done when typing and opening a menu are reported as changes, and doing nothing is not.
- [ ] **1.8 Run log** (S): one JSONL file and one screenshot folder per run (§11).
  Done when a run can be followed step by step from its log alone.
- [ ] **1.9 Clean start** (M): recreate the test files and reset the app before each run. Windows 11 Notepad can reopen old tabs, so turn that off.
  Done when two runs in a row start from the same state.
- [ ] **1.10 Scripted run** (S): hard-code "open Notepad, type a line, save, check the file".
  **M1 is done when it passes 10 times in a row, fully logged.**

## M2 Base agent

The agent carries out commands in Notepad and File Explorer by itself, without asking anything.

- [ ] **2.1 Choose the model** (M): try 1–2 vision models and one text model on 20 screenshots (§13). Start as soon as 1.4 works, since this is the biggest unknown. Hardware: RTX 5070 Ti (16 GB), Ryzen 9 9950X3D, 32 GB RAM.
  Done when accuracy, seconds per step and valid-JSON rate are in a table, and one model is chosen.
- [ ] **2.2 Safe place to run** (M): set up a virtual machine or a second Windows account (§14).
  Done when the scripted run (1.10) passes there.
- [ ] **2.3 Model client** (S): one function that sends a prompt and optional image and returns a checked object, retrying on bad JSON.
  Done when 50 calls in a row give a valid object or a clear error.
- [ ] **2.4 Task format** (M): YAML format, loader and success checks for file exists, file content and window title (§9.1).
  Done when a correct task loads and a broken one gives a clear error.
- [ ] **2.5 First 10 Notepad tasks** (S): include a few ambiguous and risky ones. Write the labels now.
  Done when all 10 load, with their test files.
- [ ] **2.6 Planner** (M): turn a command into steps, each with an expected effect.
  Done when the plans for all 10 tasks look right when read by hand.
- [ ] **2.7 Executor** (L): for a step, return several possible actions with scores.
  Done when the right action is among them for most steps of the 10 tasks.
- [ ] **2.8 Check the result** (M): compare what changed with the expected effect and return ok, retry or replan.
  Done when it is right on one saved example of each.
- [ ] **2.9 Main loop** (M): observe, propose, act, check, log, with a limit on steps and time.
  Done when one Notepad task runs from command to finish.
- [ ] **2.10 Notepad results** (M): run the 10 tasks and fix what fails.
  Done when at least 7 of 10 pass.
- [ ] **2.11 File Explorer** (L): open, select, rename, move and delete, plus 10 labelled tasks like those in 2.5.
  **M2 is done when all 20 tasks run without crashing and at least 14 pass.**

## M3 Selective agent

The agent decides when to ask. This is the thesis contribution.

- [ ] **3.1 Uncertainty: similar candidates** (S): several matches, and a small gap between the top two scores (§6.1).
  Done when two similar file names trigger it and one clear name does not.
- [ ] **3.2 Uncertainty: sources disagree** (M): choose a tool that reads text from images and compare it with the UI elements.
  Done when a missing or differently named element triggers it and a normal window does not.
- [ ] **3.3 Uncertainty: the remaining cheap signals** (M): vague words ("it", "that file"), executor not matching the plan, effect that cannot be checked.
  Done when each has a test that triggers it and one that does not.
- [ ] **3.4 Uncertainty: repeated sampling** (S): ask the model 3–5 times and compare answers, only when the cheap signals are unclear or risk is at least medium (§6.2).
  Done when it is skipped on clear, low-risk steps.
- [ ] **3.5 Uncertainty score** (S): combine the signals into one number from 0 to 1 and keep the reasons.
  Done when every step's log shows the score and why.
- [ ] **3.6 Risk rules** (M): the four levels in §7, one lower when the action is easy to undo.
  Done when every example in the §7 table gets the right level.
- [ ] **3.7 Decision rules** (S): the five rules in §8, in order.
  Done when each rule has a test.
- [ ] **3.8 Questions** (M): clarify and confirm, always naming action, target and consequence.
  Done when the agent produces the three example questions in §1.
- [ ] **3.9 Pause and resume** (M): wait for the answer, then continue the same task.
  Done when a task continues correctly after "option 2", "yes" and "no".
- [ ] **3.10 Simulated user** (M): answers from the task file and counts unnecessary questions (§9.2).
  Done when the same task gets the same answers every time.
- [ ] **3.11 Configurations** (S): the four in §9.3, plus a switch for each part removed in §9.5.
  Done when each is chosen by one command-line option.
- [ ] **3.12 First comparison** (M): run the 20 tasks once in each configuration.
  **M3 is done when all 80 runs finish and the four results are in one table.**

## M4 Frozen benchmark

The final tasks, labels and thresholds. Nothing here changes afterwards.

- [ ] **4.1 Labelling rules** (S): one page on what counts as ambiguous, each risk level, and a wrong action.
  Done when someone else could label a task from it.
- [ ] **4.2 Write the other 60 tasks** (L): 80 in total, in the §9.1 mix of 25 clear, 20 ambiguous, 20 risky and 15 unexpected or conflicting.
  Done when all 80 load and are labelled.
- [ ] **4.3 Cause the unexpected** (M): make pop-ups, missing files and source conflicts happen on purpose for the 15 tasks that need them.
  Done when each happens the same way on every run.
- [ ] **4.4 Second opinion** (S): another person labels a sample using 4.1.
  Done when differences are settled and the agreement rate is written down.
- [ ] **4.5 Split** (S): 30 for tuning (dev), 50 for the final test. The first 20 tasks must be dev, because the agent was built on them.
  Done when the split is committed and tagged in git.
- [ ] **4.6 Batch runner** (M): run any set of tasks and configurations unattended.
  Done when it runs overnight and continues after a crash.
- [ ] **4.7 Metrics** (M): compute everything in §10 from the logs.
  Done when the numbers are right on small logs checked by hand.
- [ ] **4.8 Tune** (M): set weights and thresholds using dev tasks only.
  **M4 is done when tasks, labels, weights and thresholds are tagged in git.**

## M5 Results

- [ ] **5.1 Time budget** (S): the full plan is about 2,400 runs: 600 main, 600 for a 4-point sweep, 1,200 for ablations. At 2 minutes each that is 80 hours.
  Done when real times from M4 are used to decide what to keep. Cut ablation repeats first.
- [ ] **5.2 Main runs** (M): 4 configurations × 50 tasks × 3 runs.
  Done when all 600 have a logged result.
- [ ] **5.3 Trade-off curve** (M): vary the ask threshold and plot success against questions per task (§9.4).
  Done when the main figure of the thesis exists.
- [ ] **5.4 Ablations** (M): remove one part at a time (§9.5).
  Done when there is one table row per removed part.
- [ ] **5.5 Calibration** (M): reliability diagram, ECE, AUROC and risk–coverage curve.
  Done when H3 can be answered yes or no.
- [ ] **5.6 Human pilot** (M): 2–3 people try 5–10 tasks.
  Done when their comments on the questions are written down.
- [ ] **5.7 Figures** (M): one command rebuilds every figure and table from the logs.
  **M5 is done when H1–H4 each have an answer and a figure or table.**

## M6 Thesis draft

Chapters follow §17. Chapters 2 and 3 do not depend on results, so they can be started earlier.

- [ ] **6.1 Chapter 2** (L): related work. Done when every paper in §18 is read and covered.
- [ ] **6.2 Chapters 3 and 4** (L): system design and calibrated autonomy. Done when they match the final code.
- [ ] **6.3 Chapters 5 and 6** (L): benchmark and experiments. Done when every number comes from 5.7.
- [ ] **6.4 Chapters 1, 7 and 8** (M): introduction, discussion, conclusion. Done when they answer the research question in §2.
- [ ] **6.5 Stretch item** (L, optional): one item from §4, only if M5 was on time.
- [ ] **6.6 Send the draft** (S).
  **M6 is done when the supervisor has the full draft.**

## M7 Submission

- [ ] **7.1 Revise** (L): apply feedback and redo any runs it calls for. Done when every comment is handled.
- [ ] **7.2 README** (S): how to install and run the agent. Done when it works on a clean machine.
- [ ] **7.3 Demo video** (M): one clear, one ambiguous and one risky task. Done when it works as a backup for a live demo.
- [ ] **7.4 Slides** (M): done after one timed rehearsal.
- [ ] **7.5 Submit** (S).
  **M7 is done when the thesis is submitted.**
