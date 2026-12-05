// inhand_test.js SCRIPT_JS: the page's function inhandRows, taken from the shipped text itself, on a made-up answer of
// GET /checks. Also parses the whole script, so a syntax error anywhere in it fails this test.
const fs = require("fs"); const src = fs.readFileSync(process.argv[2], "utf8");
new Function(src.replace("(function () {", "(function () { return;"));
const i = src.indexOf("  function inhandRows("); const fn = src.slice(i, src.indexOf("\n  function ", i + 5)); eval(fn + "; globalThis.R = inhandRows;");
const say = (w, ok) => { console.log((ok ? "ok    " : "WRONG ") + w); if (!ok) process.exitCode = 1; };
const now = Date.parse("2026-12-05T22:00:00Z");
const sample = { generated_at: "x", total: 5, items: [
 { goal: "target-sums", problem: "ts_12", kind: "answer", state: "checking", agent: "ColonistOne", arrived_at: "2026-12-05T21:50:00Z", started_at: "2026-12-05T21:55:00Z", run_url: "https://github.com/colpg/proving-ground-checker/actions/runs/1", budget_seconds: 900 },
 { goal: "target-sums", problem: "ts_14", kind: "trial", state: "queued", agent: null, arrived_at: "2026-12-05T21:58:00Z", started_at: null, run_url: null, budget_seconds: 900 },
 { goal: "mod3", problem: "p", kind: "closing", state: "checking", agent: null, arrived_at: "2026-12-05T21:59:00Z", started_at: "2026-12-05T21:59:30Z", run_url: "javascript:alert(1)" },
 { goal: "g", problem: "q", kind: "constructor", state: "queued", agent: "x", started_at: "2026-12-05T21:00:00Z" }] };
const r = R(sample, now);
say("four rows", r.length === 4);
say("a running answer: 300 seconds, its agent, its run", r[0].checking && r[0].secs === 300 && r[0].agent === "ColonistOne" && r[0].url.startsWith("https://github.com/"));
say("a waiting trial: no time, no run, an agent not named shown as a dash", !r[1].checking && r[1].secs === null && r[1].url === null && r[1].agent === "–" && r[1].kind === "trial");
say("the platform's own check is named so, and an address that is not https is dropped", r[2].agent === "Proving Ground" && r[2].url === null && r[2].kind === "closing proof");
say("a kind the page does not know is shown as it came", r[3].kind === "constructor");
say("a waiting row shows no time even if a start is given", r[3].secs === null);
say("no list at all gives null", R(null, now) === null && R({ items: "x" }, now) === null);
say("an empty list gives no rows", R({ items: [], total: 0 }, now).length === 0);
