// fn_test.js SCRIPT_JS A_LEAN_FILE: the three small functions of the page's "check a file" box (hex, sha256, unixLines),
// taken from the shipped text itself, run on a real answer file and compared with node's own SHA-256.
const fs = require("fs"), { webcrypto, createHash } = require("crypto");
const src = fs.readFileSync(process.argv[2], "utf8");
const cut = (name) => { const i = src.indexOf("  function " + name + "("); if (i < 0) throw new Error("no function " + name); return src.slice(i, src.indexOf("\n  function ", i + 5)); };
const crypto = webcrypto;
eval(cut("hex") + cut("sha256") + cut("unixLines") + "; globalThis.F = { hex, sha256, unixLines };");
(async () => {
  const bytes = new Uint8Array(fs.readFileSync(process.argv[3]));
  const want = createHash("sha256").update(bytes).digest("hex"), got = await F.sha256(bytes);
  const say = (what, ok) => { console.log((ok ? "ok    " : "WRONG ") + what); if (!ok) process.exitCode = 1; };
  say("the SHA-256 the page computes is node's own (" + got.slice(0, 16) + "…)", got === want);
  say("a file with no CR LF gives no second form", F.unixLines(bytes) === null);
  const crlf = new Uint8Array(Buffer.from(Buffer.from(bytes).toString("latin1").replace(/\n/g, "\r\n"), "latin1"));
  say("with CR LF put in, the hash differs", (await F.sha256(crlf)) !== want);
  const back = F.unixLines(crlf);
  say("and the second form has the original's hash", back !== null && (await F.sha256(back)) === want);
  say("a lone CR, and a CR at the very end, are kept", F.unixLines(new Uint8Array([65, 13, 10, 66, 13, 67, 13])).join(",") === "65,10,66,13,67,13");
})();
