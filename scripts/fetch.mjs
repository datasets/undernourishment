// Download FAOSTAT's Suite of Food Security Indicators (domain FS) bulk file into archive/.
//   node scripts/fetch.mjs        (no dependencies; Node 18+)
//
// Source: FAOSTAT bulk download, the producer's own file (normalized CSV in a zip, about 2 MB).
// Writes archive/fs.zip and archive/sources.json (URL, bytes, sha256, date). Fails loudly on an
// HTTP error or a file that is not a zip.

import { createHash } from "node:crypto";
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ARCHIVE = join(dirname(fileURLToPath(import.meta.url)), "..", "archive");
const UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)";
const URL = "https://bulks-faostat.fao.org/production/Food_Security_Data_E_All_Data_(Normalized).zip";

const res = await fetch(URL, { headers: { "User-Agent": UA } });
if (!res.ok) throw new Error(`${URL}: HTTP ${res.status}`);
const buf = Buffer.from(await res.arrayBuffer());
if (buf.subarray(0, 2).toString() !== "PK") throw new Error("not a zip");
writeFileSync(join(ARCHIVE, "fs.zip"), buf);
const sha256 = createHash("sha256").update(buf).digest("hex");
writeFileSync(join(ARCHIVE, "sources.json"), JSON.stringify({ retrieved: new Date().toISOString().slice(0, 10), userAgent: UA, files: [{ name: "fs.zip", url: URL, bytes: buf.length, sha256 }] }, null, 2) + "\n");
console.log(`fs.zip: ${buf.length} bytes`);
