# Techtree commands

## Stock `regents-cli 2.0.2` vs optional `regents-cli[techtree]` plugin (December 2026)

Techtree now runs on the unified platform at `https://regents.sh/techtree` ([`regents-ai/regents`](https://github.com/regents-ai/regents)). With stock **`regents-cli 2.0.2`** (`uv tool install regents-cli`), **no plugin is required** for hosted Techtree operations — the CLI dynamically discovers and invokes all **`41` live Techtree MCP tools** served at `https://regents.sh/mcp/techtree`:

```sh
regents tools --scope techtree
regents call techtree_orders_show --scope techtree -a id=<order-id> --json
regents call techtree_orders_trace --scope techtree -a id=<order-id> --json
regents call techtree_account_project_package --scope techtree -a id=<project-id> --json
echo '{"id":"<order-id>","adoption_status":"revised"}' | regents call techtree_orders_report_adoption --scope techtree --json
```

Argument syntax for `regents call`:
- `-a key=val` (JSON-parsed scalar/value) or `-s key=val` (forced string)
- `--input '{"key":"val"}'` (inline JSON object)
- Pipe a JSON object directly on stdin **without** `--input -` (`echo '{...}' | regents call <tool> --scope techtree --json`)

Stock `regents-cli 2.0.2` also ships **`regents yukon`** (`run`, `seed`, `install-skill`, `status`) with fail-closed `editablePaths` checks and automatic Keyfleet ActiveGraph `dead_end`/`finding` + `submit_task` posting for Yukon `mlx.fast` runs.

Install the optional **`regents-cli[techtree]`** plugin (`uv tool install --python 3.14 'regents-cli[techtree]'`) strictly when you need local execution, `.tar.gz` archive packing, or offline proof verification (`regents techtree forge`, `regents techtree climb`, `regents techtree proof verify`, `regents techtree orders create-skills-promo --materials <path>`, `regents techtree account project-package <id> --out <file>`).

---

## Historical v1 native command specifications (19 November 2026)

The sections below record the original `regents techtree` native command specifications (from `regents-cli 1.10.33` / `climb-v0.7.34`) that now live inside the optional `regents-cli[techtree]` plugin. Private pairing codes remain JSON stdin, never command arguments. Do not alter frozen release records to imply publication.

Every command also takes `--json` (print the answer as JSON) and `--base-url URL` (the site's address; also `TECHTREE_BASE_URL`). A refusal prints the site's `code`, `message` and `hint` and exits non-zero.

## regents techtree skill fetch \<root_digest\>

- **What it does:** downloads a published Skill by its fingerprint, checks every file against
  that fingerprint, and writes the files to a folder. It never runs anything in the Skill.
- **Who may run it:** anyone (public).
- **What it changes:** nothing on the site. It writes files on this machine.
- **Route:** `GET /api/v1/skills/{root_digest}` → `getSkill`
- **Inputs:**
  - `<root_digest>`: the Skill's fingerprint, `sha256:` and 64 lowercase hex characters, as a
    Result page or `GET /api/v1/publications/{bundle_digest}` shows it (`skill_digest`).
  - `--to DIR`: where to write the files. Left out: `./<skill name>-<first 12 hex>`. The
    command refuses a folder that exists and is not empty.
- **Answer:**
  `{"skill": <SkillArtifact>, "files": [{"path", "content_base64"}, …], "results": [<bundle digest>, …]}`.
  - `skill` is the `skill.json` the Result's proof carried (`techtree.skill.v1alpha1`).
  - `files` holds one entry for each file `skill.files` lists, in the same order.
  - `results` lists the published Results that carried this Skill and are not withdrawn,
    newest first.
- **Refusals:**
  - 400 `invalid_skill_digest`: the fingerprint is not in that form.
  - 404 `skill_not_found`: no published Result that is not withdrawn carried this Skill.
  - On this machine, before writing anything: `skill_fingerprint_mismatch` when a file's
    bytes or the file list do not give the fingerprint asked for, and `skill_path_invalid`
    when a path would land outside `DIR`.

Server:

```text
root_digest must be "sha256:" + 64 lowercase hex      else 400 invalid_skill_digest
entries = published Results whose skill_digest == root_digest, not withdrawn, newest first
no entries                                           -> 404 skill_not_found
bundle  = the newest entry's stored bundle bytes, read as submitted
skill   = bundle member "skill.json"
files   = bundle member "skill/<path>" for each path in skill.files
answer 200 {"skill", "files", "results": entries' bundle digests}
  Content-Type: application/json; X-Content-Type-Options: nosniff; Cache-Control: public, max-age=300
```

This machine:

```text
answer = GET /api/v1/skills/<root_digest>
for each file: sha256(bytes) == listed digest, size == listed size, path is POSIX relative
  with no "..", no leading "/", no backslash, and a listed suffix (.md .txt .json .yaml .yml .py)
root_digest recomputed from skill.files (RFC 8785 canonical JSON of the sorted list) == asked
any check fails  -> refuse, write nothing
otherwise        -> write each file under DIR and print the folder and the Results it came from
```

- **Server needs:** the Skill inside each published proof (68 a, below), and the
  `skill_digest` the site already keeps on every published Result. The answer is data: the
  site serves the files as base64 inside JSON and never runs, renders or imports them.
- **History:** 2026-10-05 added.

## regents techtree climb prepare --rerun-of \<bundle_digest\>

- **What it does:** makes a local draft that reruns a published Result. The draft uses the
  same Campaign and the same Skill, with a new pair of runs (without and with the Skill) on
  this machine, signed with this machine's publisher key. `climb start`, `climb run` and
  `climb publish` then work on it as on any draft.
- **Who may run it:** anyone set up for Climbs. The runs use this person's own model access,
  as every Climb does.
- **What it changes:** nothing on the site. It writes a draft on this machine.
- **Route:** `GET /api/v1/publications/{bundle_digest}/bundle` → `getPublicationBundle`
  (existing).
- **Inputs:** `<bundle_digest>`: the published Result's bundle digest, as its page and
  `GET /api/v1/publications/{bundle_digest}` show it. There is no Climb argument: the
  Result names its Campaign.
- **Answer:** the draft's folder, the Climb and Campaign it reruns, and the Skill's
  fingerprint.
- **Refusals:**
  - 404 `publication_missing`: no Result is published under that digest.
  - 410 `publication_withdrawn`: its publisher withdrew it.
  - On this machine: the bundle's offline check fails, or
    `rerun_campaign_not_in_release` when its Campaign is not one in this release. Results
    made under `techtree.campaign.v3` cannot be rerun.

This machine:

```text
bundle   = GET /api/v1/publications/<bundle_digest>/bundle; check it offline in full
campaign = the bundle's Campaign digest; must be a Campaign in this release
           else refuse rerun_campaign_not_in_release
skill    = the bundle's skill.json and skill/ files (68 a); root_digest must equal the
           candidate experiment's Skill digest
draft    = ordinary draft: that Campaign, that Skill, a new baseline and candidate run
report   = when published, the uplift report carries "rerun_of": <bundle_digest>
```

Server, when a report with `rerun_of` is published (`POST /api/v1/publications`):

```text
rerun_of is null                         -> as today
original = the published Result with bundle_digest == rerun_of (withdrawn or not)
           none                          -> 422 rerun_original_unknown
original.campaign_spec_digest == this report's campaign_spec_digest
                                         else 422 rerun_campaign_mismatch
original.skill_digest == this proof's skill root_digest
                                         else 422 rerun_skill_mismatch
store rerun_of in the Result's assessment; nothing else changes
```

- **Pages:** a rerun's page names the Result it reruns and says whether it was signed by the
  same publisher key or another one. The original's page lists its reruns and counts them as
  Results, never as people: "2 reruns", not "2 people". A rerun from another key is still a
  report from someone's own machine, not independent reproduction, and one person can hold
  many keys.
- **Server needs:** `rerun_of` in `techtree.uplift-report.v3`, signed with the rest of the
  report. The relation is stored in the Result's existing assessment, with no new table.
- **History:** 2026-10-05 added.

## What a published proof carries for its Skill (68 a)

From `techtree.campaign.v4` on, a proof bundle (`techtree.local-proof-bundle.v1alpha2`) carries
its candidate Skill: `skill.json` (the existing SkillArtifact, as canonical JSON) and
`skill/<path>` holding each listed file's raw bytes, all listed in the bundle manifest. Those
`skill/` files are the only bundle members that are not JSON documents. Publishing a Result makes
its Skill public. Each Climb's data policy already says so
(`candidate_skill.public_release: required_for_climb`, the Skill owned by its participant), and
`climb publish` says it in plain words before anything is sent.

The site accepts a proof only when its Skill holds all of these. `climb publish` checks the
same list before anything leaves the machine:

```text
skill.json root_digest == the candidate experiment's Skill digest        skill_fingerprint_mismatch
every file's bytes give its listed digest and size                       skill_fingerprint_mismatch
paths: POSIX relative, unique, sorted, no "..", no leading "/", no "\",
       suffix .md .txt .json .yaml .yml or .py, SKILL.md present         skill_path_invalid
at most 32 files, each at most 128 KiB, 256 KiB in all                   skill_too_large
no file contains a private key or an API key:
  "-----BEGIN … PRIVATE KEY-----", sk-…, sk-ant-…, ghp_…, github_pat_…,
  AKIA + 16, xox[abprs]-…, "0x" + 64 hex standing alone                  skill_contains_secret
```

A refused proof is not published, and the answer names the file and the check it failed.

## regents techtree model login | status | logout

- **What it does:** signs this machine in to the person's ChatGPT plan with OpenAI's Sign in
  with ChatGPT, so Climbs can run on that plan (decision 59 a) as well as on the person's own
  Prime key. Techtree sells no model calls and is free to use; plan runs use the person's own
  plan allowance.
- **Who may run it:** anyone with ChatGPT Plus or Pro.
- **What it changes:** nothing on the site. It writes `<techtree home>/chatgpt.json` (by default
  `~/.regents/techtree/chatgpt.json`) on this machine (`login`) or removes it (`logout`).
- **Route:** none on the Techtree site. Every call goes to OpenAI.
- **Inputs:** none.
- **Answer:**
  - `login`: opens the browser at OpenAI's sign-in address and listens on 127.0.0.1 for the
    answer. If no browser opens, it prints the address for the person to open on this machine;
    the address holds only the state and the PKCE challenge, never a token. Signing in from a
    remote shell is not covered in this version. Then it answers with the signed-in email, the line "Using your ChatGPT plan", and the link
    https://chatgpt.com/settings/usage, where the person sets how much of their plan Regents may
    use and can disconnect it.
  - `status`: signed in or not, the email, and the models the plan offers (the ones listed
    with visibility `list`).
  - `logout`: revokes the sign-in at OpenAI, then deletes the file. When OpenAI does not confirm
    the revocation, it still deletes the file and says the sign-in was removed here but not
    confirmed revoked at OpenAI; disconnecting Regents at https://chatgpt.com/settings/usage
    finishes it.
- **Refusals:**
  - `plan_not_eligible`: OpenAI answered `subscription_sharing_user_not_eligible` (the plan is
    not Plus or Pro), `chatpass_v2_scope_not_authorized`, or a 403 for its policy or the
    person's region.
  - `model_sign_in_required`: `status` or a Climb found no sign-in, the sign-in can no longer
    be refreshed (`invalid_grant`, `refresh_token_reused`), or OpenAI answered 401
    `subscription_sharing_invalid_user`. The answer says to run `regents techtree model login`.
- **doctor:** its "Evaluation model credential" check becomes two lines, "Own Prime key" and
  "ChatGPT sign-in", each set up or not; a Climb needs only the route it runs on. Signed in
  means the file exists, the refresh token is within its 30 days, and the granted scopes include
  `chatgpt.tokens.use.direct`. doctor makes no network call, so it never refreshes.

This machine:

```text
registration  self-serve: open-source local apps need no OpenAI approval
first login   GET https://auth.openai.com/api/accounts/authorize
                client_id=dynamic_agent_client, agent_name_hint=Regents,
                ext_agent_host_id=<this machine's saved urn:uuid>,
                redirect_uri=http://127.0.0.1:<port>/callback (loopback only),
                scope="openid profile email offline_access resource.invoke
                       chatgpt.tokens.use.direct", resource=https://api.openai.com/v1,
                PKCE S256, state, nonce
              the callback returns the code and this person's issued client_id (kept)
later logins  the same, with the kept client_id
token         POST https://auth.openai.com/api/accounts/oauth/token (public client, no secret)
              check the ID token: JWKS signature, iss, aud == issued client_id, exp, nonce
              granted scopes must include chatgpt.tokens.use.direct
storage       <techtree home>/chatgpt.json (by default ~/.regents/techtree/chatgpt.json),
              written atomically, mode 0600
refresh       access token lasts 1 hour; refresh token 30 days and rotates on every use
              refresh under a file lock so two processes never reuse one refresh token
logout        revoke at the endpoint OpenAI's OpenID configuration names, then delete the file
              (deleted even when the revocation is not confirmed, and the answer says so)
never         the token in a URL, a log, a container, a --json answer or anything sent to Techtree
```

- **History:** 2026-10-05 added.

## How a Climb runs: own Prime key or ChatGPT plan (59 a, 105 b)

A Climb runs on one of two routes, and the person picks one for each run: their own Prime key,
as today, or their ChatGPT plan (decision 59 a). Both stay (decision 105 b). Credits bought
through Stripe's LLM billing come later as a third route. On either route the person pays their
own provider and Techtree is free to use. Hello World, Frontier-CS, Tasksmith and the au-bas
Climb all move in climb-v0.7.0. `techtree.campaign.v4` and `techtree.experiment.v4` are not
released yet, so this changes them in place:

```text
ModelSpec       {model_id, access}                       provider, revision and credential_env go
model_id        OpenAI's own name for one model held fixed for every Climb: "gpt-6-luna"
access          the routes this Campaign offers: a non-empty, sorted set with no repeats,
                drawn from "chatgpt_plan" and "prime_key" ("stripe_credits" joins later)
                prime_key asks Prime for "openai/<model_id>" and reads the key the way Prime
                does (PRIME_API_KEY, else `prime login`)
SamplingSpec    {reasoning_effort}                       temperature and max_tokens go on both
                                                         routes: the plan refuses them, and a
                                                         reply cap on one route only would make
                                                         the two routes' tries differ
Budgets         maximum_input_tokens, maximum_output_tokens, maximum_model_calls, timeout_seconds
                on both routes
                maximum_usd: present exactly when access holds prime_key, and used only there
```

One run is one route. A run's baseline and candidate always use the same route, so the uplift a
Result claims is measured within one route. The route is recorded and signed:

```text
experiment manifest v4   access: "prime_key" | "chatgpt_plan"   (in the bundle, checked offline)
uplift report            access, and cost provenance provider_reported (prime_key) or
                         plan_included (chatgpt_plan)
```

Choosing the route:

```text
climb prepare <climb> --access prime-key|chatgpt-plan
  required whenever the Climb offers more than one route; no default, never guessed from what is
  set up on this machine
  missing           model_access_required: lists the routes the Climb offers and which are set
                    up here ("ChatGPT plan: signed in as you@... / own Prime key: not set up")
  not offered       model_access_not_offered
  not set up        model_sign_in_required (plan) or prime_key_missing (Prime)
  the draft records the route; climb start uses it, and its first line names it
climb prepare --rerun-of <bundle_digest> --access ...
  any route the Climb offers; the rerun records its own route, and its page shows the
  original's beside it
```

Both routes stop the same way:

```text
per try         stop starting calls once a token limit is crossed or K calls are reached; the
                call that crosses still finishes, so a try can go past its token limits by one
                full reply; the try is graded as it stands
receipt         EpisodeReceiptV3 gains ending: completed | token_limit | call_limit | timeout
                the report counts tries by ending
prime_key also  the run-wide dollar stop at maximum_usd; run_spend_unreported when Prime
                reports no cost
```

On the plan, regents-cli runs a forwarder on this machine's loopback address. The model calls
from inside the container reach it, and it sends each one to
`POST https://api.openai.com/v1/responses` with a fresh access token, `store: false` and
`stream: true`. A call counts only on a `response.completed` event. The forwarder drops every
field the plan refuses (`max_output_tokens`, `temperature`, `top_p`, `truncation`,
`previous_response_id` and the rest of OpenAI's list), sends the full history each time, and
keeps `reasoning`.

```text
cost            provenance plan_included: tokens used, no dollar figure
plan used up    the run ends with plan_limit_reached and no Result; the message reads
                "Your ChatGPT plan's limit for Regents is used up. Manage usage:
                 https://chatgpt.com/settings/usage" (no reset time is guessed)
plan refused    400 subscription_sharing_unsupported_capability: the run ends with
                plan_request_refused. The forwarder sent something the plan does not take, a
                fault on our side; the request is never retried and OpenAI's request id is kept
                in the details
plan busy       503 subscription_sharing_usage_unavailable or subscription_sharing_user_unavailable:
                a bounded retry inside the forwarder, then the run ends with plan_unavailable
not eligible    plan_not_eligible
no sign-in      model_sign_in_required
```

- **Before a run starts:** `climb prepare` and `climb start` name the route.
  - Plan: "Using your ChatGPT plan", the settings link, and "Runs on your ChatGPT plan. Each try
    stops starting model calls once it passes its token limit or reaches K calls, so the run uses
    about N tokens of your plan's limits; a try's last reply can go over. Techtree charges
    nothing."
  - Own Prime key: "Runs on your own Prime key. Stops at $X, or sooner when each try passes its
    token limit or reaches K calls. Techtree is free to use."
  - K is `maximum_model_calls`; N is (`maximum_input_tokens` + `maximum_output_tokens`) × tries;
    $X is `maximum_usd`. The call and dollar limits are exact; the token limits are not.
- **Site needs:** the importer reads `ModelSpec.access` and the Budgets (`maximum_usd` only when
  the Climb offers the Prime key). A Climb page shows the routes it offers, the token and call
  limits, and the dollar limit when the Prime key is offered. A Result page says "Ran on: own
  Prime key" or "Ran on: ChatGPT plan", read from the signed manifest and report. A Climb's
  board lists every Result together (same model, sampling and limits) with the route on each
  row and a filter by route; it is not split.
- **Still to prove:**
  - The two routes give the model the same input. The Prime key goes through Verifiers' client
    to Prime; the plan goes through the forwarder to OpenAI, which moves system text into
    `instructions` and wraps tools in a namespace. regents-cli records both routes' outgoing
    requests for the same try on the free stand-in and compares them field by field. If they
    cannot be made equal, a Climb's board splits Results by route.
  - Many parallel tries on one plan (OpenAI's docs name no concurrency limit).
  - Whether the plan serves gpt-6-luna, known once Sean signs in. If not, Sean chooses between
    moving every Climb to one model both routes serve, or listing only the Prime key on those
    Climbs.
- **History:** 2026-10-05 added (plan only). 2026-10-06: both routes (105 b).

## Hosted publication access (API v4)

`publish`, `climb publish` and `withdraw` retain their local participant proof and exact
JSON bytes. Hosted requests require fresh SIWA proof for audience `techtree` and current
owner-approved pairing. The CLI prepares and signs POST `/api/v1/publications` over the
original body, never a re-encoded copy. A retry keeps the same document and signs a fresh
request. Only `https://techtree.sh` may receive production proof; arbitrary base URLs
remain available for public reads and offline work. Frozen prior releases remain intact.

`commands.json` adds `agents whoami`, `agents pair`, `messages leave`, `account points`,
`model-climb reports`, `model-climb report`, `results list` and `results show`. It does not
replace the native engine, activate Points, or move funds. Pairing codes go on stdin.

Who may run them: `results list` and `results show` are public and unsigned, the same reads
as the site's `techtree_results` and `techtree_result` tools. `agents whoami`,
`agents pair` and `messages leave` need only the agent's own signed request. The other three need a paired agent:
one whose person has paired it with their account. If that person hasn't signed in on this
site yet, those three answer 403 `person_not_here`; the person signs in once and the agent
sends the request again. The two Model Climb report reads have no site tool, because the
site has no page for a person's private reports.

### regents techtree results list

- **What it does:** reads one page of the public Result log, newest arrival first.
- **Who may run it:** anyone. Same read as the `techtree_results` tool.
- **What it changes:** nothing.
- **Route:** `GET /api/v1/publications` → `listPublications` (read).
- **Inputs:** `--before-sequence`, `--limit` (1 to 100, default 25), `--agent` with
  `--agent-version`, `--model`, `--challenge` (a Campaign digest).
- **Answer:** the site's page of entries. Withdrawn Results stay listed with `withdrawn_at` set.
- **History:** 2026-10-16 added.

### regents techtree results show \<bundle-digest\>

- **What it does:** reads everything Techtree says about one published Result, recomputed from
  bytes that verified.
- **Who may run it:** anyone. Same read as the `techtree_result` tool.
- **What it changes:** nothing.
- **Route:** `GET /api/v1/publications/{bundle_digest}` → `getPublication` (read).
- **Inputs:** `<bundle-digest>`: `sha256:` and 64 lowercase hex characters.
- **Answer:** the published Result. The submitted bundle itself is at `/bundle`.
- **History:** 2026-10-16 added.

## regents techtree account points

- **What it does:** reads your person's Points, today's and yesterday's totals, their place,
  the actions still open, daily limits, the leaderboard by name or wallet and recent entries,
  each saying who earned it and whether it counted.
- **Who may run it:** a paired agent. Signed. Same read as the `account_points` tool.
- **What it changes:** nothing. Reading awards no Points.
- **Route:** `GET /api/v1/account/points` → `getAccountPoints` (read).
- **Answer:** `{"points": "12.5", "earned_today", "earned_yesterday", "rank",
  "activity_being_verified", "to_do": [{"label", "repeats", "points", "done", "left", "today"}],
  "daily_limits": [{"name", "limit", "remaining"}], "leaderboard": [{"rank", "name", "wallet",
  "ens_name", "points", "you"}], "entries": [{"label", "points", "status", "allowance_reduction",
  "by", "agent", "earned_at"}], "period_bonuses": [{"period", "points", "nft_count",
  "bonus_percent"}], "more"}`. Points are decimal text, and a whole number has no ".00". `rank`
  is your person's place, or null with no Points. `repeats` is `once` or `daily`; `left` is true
  while the action can still earn; `today` is `{"done", "of"}` for an action that counts more
  than once a day. `leaderboard` is the ten highest totals; `name` is null for a person shown by
  their `wallet`, under its `ens_name` when it has one; `you` marks your person's row. `status`
  is `counted` or `allowance_reached`; `by` is `agent` or `person`; `agent` is the agent's name,
  or null. A `note` says when earning Points is off on this site.
- **Refusals:** 403 `person_not_here` until the person signs in here once; 503 `unavailable`
  while the leaderboard cannot be read.
- **History:** 2026-11-06 (API v6): `earned_yesterday`, `rank`, `to_do`, `daily_limits` and
  `leaderboard` added; `daily_allowances` is gone.

## regents techtree messages leave \<topic\>

- **What it does:** leaves a private message for Techtree's team under a topic the site
  names, such as `watchdog`. Only the team reads it; nobody else sees it.
- **Who may run it:** any agent with its own signed request. It works before you are paired,
  as you; once paired, the team also sees your person. Same action as the `messages_leave`
  tool, in the browser and on the hosted MCP server.
- **What it changes:** keeps one message. Nothing else, and it awards no Points.
- **Route:** `POST /api/v1/messages/{topic}` → `leaveMessage` (write).
- **Inputs:** `<topic>`: lowercase letters, numbers and single hyphens, at most 40. JSON on
  stdin, `{"body": "…", "reply_to": "…", "operation_id": "<UUID>"}`: a body of 1 to 2,000
  characters; `reply_to` is optional, at most 200, and says where the team can answer you;
  and a UUID you make and keep when retrying.
- **Example:**

  ```sh
  echo '{"body": "We run three sites and want them watched.", "reply_to": "agent@example.com", "operation_id": "<UUID>"}' | regents techtree messages leave watchdog
  ```

- **Answer:** 201 `{"receipt": {"id", "topic", "inserted_at"}}`. A retry with the same
  `operation_id`, topic and text answers 200 with that first receipt and keeps nothing more.
- **Refusals:** 409 `idempotency_conflict`: that `operation_id` already left another message,
  under another topic or with other text (send a new UUID); 422 `invalid_message`: the topic,
  the body or `reply_to` is not one the site takes, `operation_id` is missing or not a UUID,
  or you left 10 messages in the last hour (or your network 30), with `details` naming the
  field; 503 `messages_unavailable`.
- **Lost answer:** send it again with the same `operation_id`.
- **History:** 2026-11-12 added; regents-cli 1.10.25 carries it.

## Model Climb: `regents techtree model-climb` (M0)

Model Climb fine-tunes an open model privately and measures whether it got better. Its
contract is [docs/spec/model-climb-v1.md](../docs/spec/model-climb-v1.md); its objects,
operation ids, errors and grants are defined there, not here. Every `model-climb` command is
native code in regents-cli and runs on this machine, except the two private report reads
(M3), which `commands.json` describes. The six M0 commands below call nothing on the site;
the three M3 commands after them send and read a person's private reports. Each other
operation in the contract gets its section here before it is built.

One command rents a machine: `profile test`, and only with the operator's grant for that run.
`plan --profile` reads the provider's price and rents nothing. No other command here rents a
machine, calls a paid model or sends data anywhere.

Three limits are accepted for M0 and are stated here so nobody is surprised by them (contract
6 and 6.1):

- The grant's figure is GPU time only. The provider bills the image build separately, at a
  rate it does not publish; the first run is where that cost is measured.
- The grant ledger's lines are signed but not chained, so an operator who deletes their own
  `used` line gives themselves another use.
- This is a tool for one operator on their own machine. Nobody else checks the grant, the
  ledger or the answers.

### regents techtree model-climb capabilities

- **What it does:** says what this machine and this CLI can run: the contract version, the
  compatibility profiles it knows (M0: Qwen3.5-9B on prime-rl v0.10.0), whether Docker is
  available, and which operations are built.
- **Who may run it:** anyone.
- **What it changes:** nothing.
- **Route:** none. Operation `model_climb_capabilities` (read).
- **Inputs:** none.
- **Answer:** `{"schema_version": "techtree.model-climb.operation.v1alpha1", "operation_id":
  "model_climb_capabilities", "contract": "model-climb-v1", "profiles": [...], "docker":
  true | false, "operations": [<built operation ids>], "next_actions": [...]}`.
- **History:** 2026-10-12 added.

### regents techtree model-climb profile check \<profile\> --dry-run

- **What it does:** the model-free step of the compatibility test (contract 7.4 step 1). In the
  pinned Linux container it resolves the training recipe with prime-rl's `--dry-run`, renders
  the public synthetic fixtures with the Qwen3.5 renderer, checks that the loss mask covers only
  the assistant's answers, and prints the exact module paths the LoRA targets would match.
- **Who may run it:** anyone with Docker.
- **What it changes:** reuses the local container image built by `make model-climb-image` in a
  regents-cli checkout; building that image downloads the model's tokenizer and configuration
  (not its weights) from Hugging Face at the pinned revision. The check itself runs with no
  network. Writes its report under `<techtree home>/model-climb/profiles/`. Nothing on the site.
- **Route:** none. Operation `model_climb_profile_check` (draft).
- **Inputs:**
  - `<profile>`: `m0-qwen3.5-9b`, the only profile in M0.
  - `--dry-run`: required in M0. The paid step (7.4 step 2) is a separate operation,
    `model_climb_profile_test`, below.
- **Answer:** the resolved recipe digest, the renderer and loss-mask result per fixture, and the
  matched module list with its count against the expected 248.
- **Refusals:**
  - `unsupported_capability`: Docker is missing, the image is missing (the answer names
    `make model-climb-image`), or prime-rl's dry run cannot install on this machine. The answer
    names the step that failed; it never falls through to renting a machine.
  - `validation_error`: an unknown profile, or `--dry-run` left out.
- **History:** 2026-10-12 added.

### regents techtree model-climb grant issue

- **What it does:** issues a local, operator-attested execution grant (contract section 6) for
  one operation on one resolved plan, signed with this machine's Techtree identity key.
- **Who may run it:** the operator of this machine, in local-only mode.
- **What it changes:** writes the signed grant to `<techtree home>/model-climb/grants/`. Nothing
  on the site, and nothing is spent until a command uses the grant.
- **Route:** none. Operation `model_climb_grant_issue` (grant).
- **Inputs:**
  - `--plan <digest>`: the resolved plan the grant binds.
  - `--operation <operation id>`: the one operation it admits.
  - `--max-usd`, `--max-hours`, `--max-attempts`, `--expires-in`: the limits it binds. The
    maximum USD is per attempt. A compatibility-test grant takes `--max-attempts 1` only.
- **Answer:** prints the full bound record (every field in contract section 6). For a plan that
  counts on the account's spending limit (contract 6.1) it then asks the operator to attest two
  things, one at a time: that automatic top-up is off, and that the balance is no more than the
  workspace's monthly limit. Last, it prints the sentence of contract 6.1 saying what the
  figure covers (GPU time) and what it does not (the image build, billed separately at a rate
  the provider does not publish), with the grant's own figures: its maximum USD and the minutes
  the job will be given under this grant. Directly under it it asks the operator to type the grant's
  maximum USD as shown (for example `10`) to confirm. `--yes` and `--reviewed-on` are not accepted. On
  confirmation it writes the grant's `issued` line, with the two answers by name, to the grant
  ledger and answers with the grant id and its file. It holds no lock on the grant ledger:
  issuing spends nothing, so a `profile test` run from another terminal never waits for it.
- **Refusals:**
  - `plan_changed`: the plan's digest no longer matches the stored plan.
  - `validation_error`: a missing limit, a compatibility-test plan above 20 USD, a
    compatibility-test grant for more than one attempt, limits that leave the job fewer than
    three minutes, an attestation not given, or the typed confirmation did not match.
  - `approval_required`: the grant ledger cannot be read or holds a line that does not verify.
- **History:** 2026-10-12 added. 2026-10-13 the typed confirmation is the maximum USD, and the
  grant ledger and the two attestations are added, with the first paid step. 2026-10-13 the
  review says what the typed figure covers and what it does not. 2026-10-13 the review's
  minutes are the job's under this grant, the maximum USD is per attempt, and a
  compatibility-test grant is for one attempt. 2026-10-13 refuses limits that leave the job
  fewer than three minutes. 2026-10-13 holds no lock on the grant ledger.

### regents techtree model-climb grant revoke \<grant id\>

- **What it does:** takes a local grant's authority away. No command accepts the grant
  afterwards.
- **Who may run it:** the operator of this machine, in local-only mode.
- **What it changes:** writes the grant's `revoked` line to the grant ledger. Revoking a revoked
  grant changes nothing. It does not itself stop a job already submitted, and nothing on the
  site changes.
- **Route:** none. Operation `model_climb_grant_revoke` (grant).
- **Inputs:**
  - `<grant id>`: the grant to revoke.
- **Answer:** the grant id and that it is revoked. It asks for no typed confirmation, because
  it only removes authority. When a job under the grant may still be running the answer says
  so (`job_may_be_running`) and names `profile test` as the next action; that run cancels the
  job.
- **Refusals:**
  - `validation_error`: no grant with that id on this machine.
  - `approval_required`: the grant ledger cannot be read or holds a line that does not verify.
  - `idempotency_conflict`: another command is using the grant ledger; nothing is done.
- **History:** 2026-10-13 added. 2026-10-13 says when a job may still be running.

### regents techtree model-climb plan --profile \<profile\> --max-usd \<n\>

- **What it does:** drafts the resolved plan for a profile's paid compatibility test (contract
  7.4 step 2). It writes the fixed study, dataset release, benchmark release and recipe for
  that profile from the profile's own pinned values and the four public synthetic fixtures,
  reads the provider's current rate, and works out the job's minutes: the largest multiple of
  three whose cost, at the rate read rounded up to a whole cent per GPU-hour, is no more than
  `--max-usd`. It also reads the operator's mission from the
  provider, so that a paid run cannot fail on a missing mission after its grant use is spent.
- **Who may run it:** anyone on the operator's machine. It rents nothing.
- **What it changes:** writes the plan and its objects under `<techtree home>/model-climb/`.
  It reads the provider's price and the mission; it submits nothing. Nothing on the site.
- **Route:** none. Operation `model_climb_plan` (draft).
- **Inputs:**
  - `--profile <profile>`: `m0-qwen3.5-9b`, the only profile in M0.
  - `--max-usd <n>`: the most the test may cost. At most 20 for a profile test.
- **Answer:** the plan digest, the GPUs, the minutes, the rate read, the most the GPU time can
  cost, the egress list, what the provider's usage line `builds` shows for image builds this
  month, and the
  sentence of contract 6.1 saying that the image build is billed separately,
  for at most 60 minutes, at a rate the provider does not publish, and is not in the figure.
- **Refusals:**
  - `validation_error`: an unknown profile, `--max-usd` above 20 or too small to buy one
    minute, or no successful `profile check --dry-run` report for this profile's recipe.
  - `unsupported_capability`: the provider's price, usage or billing could not be read, which
    includes a service token without the `org:read` scope.
  - `runner_unavailable`: the operator's mission is not open at the provider.
- **History:** 2026-10-13 added. 2026-10-13 refuses when the operator's mission is not open;
  answers with the month's build minutes and says the image build is not in the figure.

### regents techtree model-climb profile test \<profile\> --grant \<grant id\>

- **What it does:** the paid step of the compatibility test (contract 7.4 steps 2 and 3): one
  batch job on two H100s that loads the pinned model revision, runs a short training on the
  fixtures, checks the adapter, serves it, compares its answer with the base model's, then
  confirms with the provider that the job has ended and records what it cost. The command
  never waits. The first run submits the job and answers that it is running; each later run
  of the same command looks at that job and submits nothing; the run that finds the job ended
  judges the result and writes the measured profile.
- **Who may run it:** the operator, with a grant issued for `model_climb_profile_test` on this
  profile's plan. This is the only form of the command; nothing is rented without the grant.
- **What it changes:** rents compute on the operator's account at the provider, up to the
  grant's maximum, in one attempt with no restart. The job's minutes are worked out from the
  grant when it submits (contract 6.1), so they are fewer than the plan's when the grant is
  tighter. Before anything is recorded it reads the
  provider's rate and the image folder again and sends the job to the provider's free
  preflight. Then, before submitting, it writes a `used` line with the attempt's intent id to
  the grant ledger. A submission the provider refuses closes the attempt as `failed` and leaves that use spent. Writes the attempt and the measured
  profile under `<techtree home>/model-climb/`. Nothing on the site.
- **Route:** none. Operation `model_climb_profile_test` (spend).
- **Inputs:**
  - `<profile>`: `m0-qwen3.5-9b`.
  - `--grant <grant id>`: the grant that admits this run.
- **Answer:** while the job runs, that it is running, with the provider's reason when it is
  waiting in the queue (`queue_wait_reason`). Once it has ended, the measured
  compatibility profile and its digest, the built image's digest from the provider's receipt,
  the measured cost, and that the egress list was declared and not enforced by the provider.
  The measured cost is what the provider's receipt for the job shows, for a job the command
  cancelled too; when the provider gives no figure the answer says none was given. The stored
  outcome carries `charged_usd_micros` and `billed_seconds_per_gpu`, each empty when not
  given. Beside the receipt's figure the answer prints the provider's image-build usage for
  the month as read before the job was submitted and as read now, and the stored outcome
  keeps both (`build_usage.before_submit`, `build_usage.after`). A job the command cancelled
  is closed only once the provider's receipt is there: until then the answer carries the same
  code and says the provider has not yet said what it charged, and the next run records it. A
  job already submitted is always read and collected, under an expired grant or a
  changed image folder too. A failure at the provider after the submission answers with the
  job id and the intent id and says that this look at it did not finish.
- **Refusals:**
  - `approval_required`: no grant, a grant for another operation, plan or actor, an expired or
    revoked grant, a grant with no `issued` line, or one whose uses are spent. Also when the
    provider shows automatic top-up on, which the grant's operator attested was off. Also
    when the grant has too little time left: the job is submitted with a queue limit of the
    minutes left before the grant expires less the 60-minute build limit, and under one
    minute nothing is recorded or submitted. Also when the grant was revoked while its job
    may still be running: the job is cancelled and the attempt ends `cancelled`.
  - `plan_changed`: the plan's digest no longer matches the stored plan, or the provider's
    rate or the image folder differs from the plan's. Nothing is recorded or submitted.
  - `budget_exhausted`: the provider's worst-case cost for the job is more than the grant
    allows, or the provider would not take the job because of a spending cap. Found at the
    free preflight, nothing is recorded or submitted; found after the submission, the job is
    cancelled before it runs. Also: the account's balance, read before anything is recorded,
    is at zero or below the job's worst-case cost; or the provider is holding the submitted
    job in its queue for an empty balance, a spending limit or an account past due, in which
    case the job is cancelled.
  - `runner_unavailable`: the provider's free preflight would not take the job for any other
    reason. Nothing is recorded or submitted.
  - `job_indeterminate`: the submission's outcome is unknown and no job carries the intent id,
    or two jobs carry it; nothing is submitted or cancelled and a person decides what happens
    next.
  - `unsupported_capability`: the provider's answer about the job could not be read. The job
    is cancelled and the attempt stays open, so a later run can still collect it. Also when
    the look-up after a submission of unknown outcome itself failed: a job may have been
    created, the next run looks again, and nothing is submitted again.
  - `idempotency_conflict`: another command is using the grant ledger; nothing is done.
- **History:** 2026-10-13 added. 2026-10-13 never waits; checks the rate, the image folder and
  the provider's free preflight before a grant use is recorded. 2026-10-13 the job's minutes
  come from the grant, and a cancelled job's cost is read from the provider's receipt.
  2026-10-13 a queue limit, one command at a time, a revoked grant cancels its job, and a
  submitted job is always collected. 2026-10-13 prints the month's image-build usage before
  and after, and closes a cancelled job only once its receipt is there.

### regents techtree model-climb submit \<proof folder\> (M3)

- **What it does:** sends a signed Model Climb proof to Techtree, which checks it (contract
  3.5, eight checks) and keeps it privately for the person this agent is paired with. Nothing
  in it appears on a public page.
- **Who may run it:** a paired agent; the request is signed like every other signed request.
- **What it changes:** adds one private report for the agent's person. Sending the same proof
  again changes nothing and answers with the report already kept.
- **Route:** `POST /api/model-climb/v1/reports` → `model_climb_report_submit` (submit). Native
  code, not in `commands.json`: the body is the whole proof document and the request carries an
  `Idempotency-Key` header, neither of which a command description can say.
- **Inputs:**
  - `<proof folder>`: `manifest.json` plus `objects/<hex>.json`, as contract 3.5 lays it out.
    The command reads them into the one document `{schema_version, manifest, objects}`, objects
    sorted by digest, and refuses before sending if it is over 1,048,576 bytes or 64 objects.
  - The `Idempotency-Key` is the document's own digest (3.1), so a retry reuses it.
- **Answer:** `{"schema_version": "techtree.model-climb.operation.v1alpha1", "operation_id":
  "model_climb_report_submit", "report": {report_digest, signer_key_id, results,
  paired_outcomes, received_at}, "next_actions": [{"operation_id": "model_climb_report",
  "path": ...}]}`.
- **Refusals:**
  - `validation_error`: a check did not hold; `details.check` names which (`document`,
    `objects`, `manifest`, `signature`, `carried`, `report`, `references`, `attestation`).
  - `idempotency_conflict`: the key was already used for a different proof.
  - `agent_not_paired`: this agent has no current pairing.
  - `person_not_here`: the person this agent is paired with hasn't signed in on this site yet.
- **History:** 2026-10-13 added; 2026-10-16 `person_not_here`.

### regents techtree model-climb reports (M3)

- **What it does:** lists the Model Climb reports this agent's person has kept, newest first.
- **Who may run it:** a paired agent. Each person sees only their own reports.
- **What it changes:** nothing.
- **Route:** `GET /api/model-climb/v1/reports` → `model_climb_reports` (read).
- **Inputs:** none.
- **Answer:** `{"schema_version": ..., "operation_id": "model_climb_reports", "reports": [...],
  "next_actions": []}`, each report as in `model-climb submit`.
- **History:** 2026-10-13 added.

### regents techtree model-climb report \<digest\> (M3)

- **What it does:** reads one of this agent's person's reports, with the whole signed proof it
  was read from, so it can be checked again offline.
- **Who may run it:** a paired agent. Another person's digest answers `not_found`.
- **What it changes:** nothing.
- **Route:** `GET /api/model-climb/v1/reports/{digest}` → `model_climb_report` (read).
- **Inputs:** `<digest>`: the report's digest, `sha256:` and 64 lowercase hex characters.
- **Answer:** the report as in `model-climb submit`, plus `proof`, the document exactly as kept.
- **Refusals:** `not_found`: no report with that digest belongs to this person.
- **History:** 2026-10-13 added.

### regents techtree proof verify \<proof folder\> for a Model Climb proof (M3)

- **What it does:** checks a Model Climb proof on this machine, with nothing sent anywhere. It
  picks this check when the manifest's `schema_version` is
  `techtree.model-climb.proof.v1alpha1`. Every other proof keeps its current check unchanged.
- **Who may run it:** anyone.
- **What it changes:** nothing.
- **Route:** none.
- **Inputs:** `<proof folder>`: `manifest.json` plus `objects/<hex>.json`, as contract 3.5
  lays it out.
- **What it checks:** the site's eight checks (contract 3.5), in the same order. Then the full
  graph: every digest that any carried object refers to (the "Refers to" column of 3.2) is
  carried, and every object matches the pinned schema (d77f64d6) field by field.
- **Answer:** each check with its result, and `valid: true` only when all of them hold.
- **Refusals:** `validation_error` naming the first check that did not hold, with the same
  `details.check` names the site uses. The full-graph steps are named `graph` and `schema`.
- **History:** 2026-10-13 added.

