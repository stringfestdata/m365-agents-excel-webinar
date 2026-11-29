# Microsoft 365 agents for Excel users

These notes develop one example in three stages: a focused chatbot, a receipt-to-Excel workflow, and the same procedure packaged as a skill. They accompany a 45-minute Stringfest Analytics session with George Mount. Follow along where your account supports the features, or use the files afterward.

## What is a declarative agent, and why use one?

A declarative agent is a configured Microsoft 365 Copilot experience with a particular job, instructions, knowledge, and supported capabilities. You describe what it should do and what it can use; Microsoft supplies the underlying model and orchestration. You are configuring an assistant, not training a new model or automatically creating an autonomous process.

The practical reason to build one is often the handoff: someone can open a prepared assistant instead of reconstructing the same sources and instructions for each conversation. A 'glorified chatbot' that reliably helps a colleague find the right reference can be useful. The name 'agent' does not remove the need to check its answers.

In this example, **instructions** describe the role and behavior; **knowledge** supplies the expense-code reference; the **current request** supplies receipts; **capabilities** allow supported operations such as file creation; and a **skill** packages a repeatable method. A skill is not a separate employee or a guarantee of correct results.

## Before starting

1. Download and extract this repository. Keep `receipt-review.zip` intact for the later skill upload.
2. Open `receipts/ExpenseCodes.xlsx` in Excel. It lists five accounts and their descriptions. Open the first receipt PDF so you can check its date and total yourself.
3. Sign into Microsoft 365 Copilot with your work or school account. Locate Agents (or Agents & Skills) and New agent. The exact labels and available capabilities vary by account and rollout.
4. Check for Knowledge/file upload, file-generation capability, and a Skills upload control. Use only these teaching files. If a feature is missing, follow the explanation and return to it when your account supports it.

Current Microsoft references: [Agent Builder](https://learn.microsoft.com/en-us/plugins/agent-builder), [adding knowledge](https://learn.microsoft.com/en-us/plugins/agent-builder-add-knowledge), [adding a skill](https://learn.microsoft.com/en-us/plugins/agent-builder-add-skills). Licensing, organization policy, and the supported host matter; a personal Copilot subscription is not a blanket prerequisite or guarantee of access.

## 1. Build a very focused chatbot

1. Choose New agent and open Configure (or skip the guided description if that option appears).
2. Name the agent **Expense Review Guide**. Copy the description and VERSION 1 from `agent-instructions.txt` into the corresponding fields.
3. In Knowledge, upload `receipts/ExpenseCodes.xlsx`. Wait for it to finish preparing. This is a copy of a reference file, not a live connection to the workbook on your computer.
4. Keep unrelated sources off for this demonstration. If Only use specified sources is available, explain that it prioritizes selected sources for knowledge searches; it does not eliminate all general model knowledge. Instructions and checks still matter.
5. Open Preview/Try it. Run prompts 1 and 2 from `prompts.txt`.

For the taxi question, check for **5003, Ground Transportation**, supported by the workbook description mentioning ground travel, taxis, and buses. For the software-subscription question, the reference has no software account. A useful answer identifies that gap and asks for guidance rather than quietly assigning an unrelated code.

This first version earns its place by making a reference easier for someone else to use. If you only have one question, attaching the file to a regular chat may be enough.

## 2. Extend the same agent to receipts and an Excel report

1. Replace the Instructions with the VERSION 1 paragraph plus VERSION 2's procedure. Read the important rules before pasting: one row per receipt total, explicit treatment of missing dates, source-based account lookup, and a check of the output.
2. Enable the capability for creating documents/charts/code if it is available. Keep the expense-code workbook as knowledge. Receipt PDFs are the inputs for this request, not a permanent policy library.
3. Save/update the agent as the interface requires. Open a new preview conversation, attach `receipt_1_restaurant.pdf`, and run prompt 3.
4. Open the returned workbook when one is generated. Check the file itself, including its worksheet, structured table, date, numeric total, source filename, and account code. A chat message saying 'done' is not the check.
5. Start another clean conversation, attach all five PDFs separately, and run prompt 4. Open the report and inspect both routine and awkward cases.

The sample receipts provide these source controls:

| File | Date on receipt | Receipt total | Review point |
|---|---|---:|---|
| receipt_1_restaurant.pdf | 2026-02-21 | 25.07 | Meals & Entertainment, code 5001 |
| receipt_2_office_supplies.pdf | 2026-02-18 | 101.28 | Office Supplies, code 5005 |
| receipt_3_uber.pdf | 2026-02-19 | 43.45 | Ground Transportation, code 5003 |
| receipt_4_hotel.pdf | 2026-02-15 | 265.55 | Hotel & Lodging, code 5004, with restaurant charge flagged |
| receipt_5_grocery_no_date.pdf | Missing | 22.69 | Date remains blank; business purpose and classification need review |
| Total | | **458.04** | **Five receipt rows** |

For this exercise only, the hotel total remains one lodging row, with its **48.20 restaurant charge** called out for allocation review. Do not silently count the restaurant line again or treat this simplifying rule as an employer's policy. The Fresh Market receipt has no date, and groceries alone do not prove a business meal. A convincing report preserves those gaps.

If a receipt is unreadable or the host cannot create a workbook, say what failed. A table in chat can support the explanation, but it is not proof that an .xlsx was generated. Re-run a corrected input or use the verified source controls to discuss the limitation.

## 3. Put the repeatable procedure in a skill

1. Open `receipt-review/SKILL.md` in a text editor. The YAML front matter identifies the name and when the skill applies. The body separates Inputs, Procedure, and Output. It describes the same receipt task, including what to check.
2. In the agent's Configure pane, open Skills > Add/Upload and select the inner `receipt-review.zip`. Inspect the installed skill's name, description, and content. `SKILL.md` is at the ZIP root; do not upload the entire repository ZIP as a skill.
3. Replace the long VERSION 2 configuration with VERSION 3 in `agent-instructions.txt`. The agent keeps its role, while the attached skill owns the detailed receipt procedure. Avoid maintaining conflicting copies of the same method in both places.
4. Keep the same knowledge source and file-generation capability. Start a new preview conversation, attach the five receipts, and run prompt 5.
5. Check the same five source totals, missing date, review flag, and 458.04 reconciliation. Packaging a method does not remove those checks.
6. In a fresh chat with no receipt attachments, run prompt 6. It should request the current receipt PDFs instead of pretending it can review receipts that were not supplied.

The skill ZIP is a new adaptation of the original receipt example. Its structure and source controls are checked; live results remain dependent on the selected Microsoft 365 host and should be rehearsed before presenting. If Skills is unavailable, inspect the file and continue using VERSION 2; do not present that fallback as an executed skill.

Editing the local SKILL.md does not update the uploaded copy. Rebuild the ZIP with SKILL.md at its root, replace/re-upload the skill through the supported UI, inspect it, and start a fresh chat. A skill that assumes active-worksheet editing in Excel may need changes before it works in Agent Builder.

## Choose the tool for the actual job

| Job | A useful starting point | Why |
|---|---|---|
| Ask one question about a file | A prompt with the file attached | Little setup and no maintained agent |
| Repeat a known procedure in an existing assistant | A skill | Saves the method without requiring a separate agent |
| Give colleagues a prepared reference assistant | A declarative agent | Packages the role, sources, and supported capabilities |
| Import, clean, join, and refresh regular tables | Power Query | Explicit transformations you can inspect and refresh |
| Read varied receipt documents and explain ambiguity | A supported AI workflow, with checks | Handles variable text; results still need review |
| Edit the workbook currently open | Copilot in Excel or native Excel tools | Keeps the work in its intended destination |
| Trigger actions across business systems | Evaluate Power Automate or Copilot Studio | Requires a workflow, permissions, monitoring, and ownership |

Power Query can also extract suitable PDF tables; 'PDF' alone is not a reason to build an agent. Ask whether the layout is consistent, the transformations are repeatable, and the exceptions require interpretation. An agent can help interpret a messy input while a deterministic refresh process handles the downstream data.

Finish with one small next step: choose a recurring task and decide whether it needs a better prompt, a skill, an agent, or a refreshable query. Test the smallest useful version against an answer you can check.
