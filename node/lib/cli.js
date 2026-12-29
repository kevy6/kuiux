#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

// الأنبوب يُغلق قبل نهاية الخرج (kuiux fonts | head) فليس ذلك خطأ.
process.stdout.on("error", (error) => {
  if (error.code === "EPIPE") process.exit(0);
  throw error;
});

const OK = 0;
const REFUSED = 1;
const USAGE = 2;

const NAME = "KUiUx";
const TAGLINE = "قواعد ومراجع وصفحات عربية، لبناء واجهات تُقرأ من اليمين إلى اليسار.";

const COMMANDS = [
  ["install", "ينسخ مجلد المهارة وملف AGENTS.md إلى مشروع."],
  ["list", "القواعد الست، وكل ملف وما يصلح له."],
  ["fonts", "جدول الخطوط، العربية واللاتينية."],
  ["search", "يبحث عن كلمة أو أكثر في كل ملف، ويطبع الملف والسطر."],
];

const ALIASES = {
  "تثبيت": "install",
  "قائمة": "list",
  "خطوط": "fonts",
  "بحث": "search",
};

const HELP = {
  install: [
    "الاستعمال: kuiux install [مجلد] [--force]",
    "ينسخ مجلد المهارة وملف AGENTS.md إلى المجلد المذكور، أو إلى المجلد الحالي.",
    "",
    "  --force   يستبدل مجلدا أو ملف AGENTS.md موجودا من قبل",
  ],
  list: [
    "الاستعمال: kuiux list",
    "القواعد الست، ثم كل ملف في المهارة وما يصلح له.",
  ],
  fonts: [
    "الاستعمال: kuiux fonts",
    "جدول الخطوط: العربية أولا، ثم اللاتينية التي تُزاوج معها.",
  ],
  search: [
    "الاستعمال: kuiux search <كلمة> [كلمة ...]",
    "يطبع كل سطر فيه الكلمات كلها، بالملف ورقم السطر.",
    "",
    "مثال: kuiux search تباعد الأسطر",
  ],
};

const ART = [
  "██╗  ██╗  ██╗  ██╗  ██╗   ██╗  ██╗  ██╗  ██╗",
  "██║ ██╔╝  ██║  ██║  ╚═╝   ██║  ██║  ╚██╗██╔╝",
  "█████╔╝   ██║  ██║  ██╗   ██║  ██║   ╚███╔╝ ",
  "██╔═██╗   ██║  ██║  ██║   ██║  ██║   ██╔██╗ ",
  "██║ ╚██╗  ╚█████╔╝  ██║   ╚█████╔╝  ██╔╝╚██╗",
  "╚═╝  ╚═╝   ╚════╝   ╚═╝    ╚════╝   ╚═╝  ╚═╝"
];

const ART_WIDTH = ART[0].length;

if (new Set(ART.map((line) => line.length)).size !== 1 || ART.length !== 6) {
  throw new Error("سطور الشعار ليست ستة سطور متساوية الطول");
}

const FOLDER = "kuiux-skill";
const TEXT = [".md", ".html", ".css", ".js", ".txt", ".json", ".toml", ".yml"];

function say(line = "") {
  process.stdout.write(line + "\n");
}

function problem(message) {
  process.stderr.write("kuiux: " + message + "\n");
}

function width() {
  const fromEnv = process.env.COLUMNS || "";
  if (/^\d+$/.test(fromEnv)) {
    return Math.max(20, Math.min(parseInt(fromEnv, 10), 96));
  }
  const columns = process.stdout.columns || 0;
  if (columns > 0) {
    return Math.max(20, Math.min(columns, 96));
  }
  return 80;
}

function interactive() {
  return Boolean(process.stdout.isTTY);
}

function wordmark(columns) {
  if (interactive() && columns >= ART_WIDTH) {
    return ART.slice();
  }
  return [NAME];
}

// مكافئ textwrap: نفس التقسيم إلى قطع، ونفس كسر الكلمة الطويلة، ونفس الإزاحة.
const WORD = /[\p{L}\p{N}_]/u;

function splitChunks(text) {
  const clean = String(text).replace(/[\t\n\v\f\r]/g, " ");
  const chunks = [];
  for (const part of clean.split(/(\s+)/)) {
    if (!part) continue;
    if (/^\s+$/.test(part)) {
      chunks.push(part);
      continue;
    }
    let start = 0;
    for (let index = 0; index < part.length; index += 1) {
      if (part[index] !== "-") continue;
      let before = 0;
      for (let back = index - 1; back >= 0 && WORD.test(part[back]); back -= 1) before += 1;
      const after = index + 1 < part.length && WORD.test(part[index + 1]);
      if (before >= 2 && after) {
        chunks.push(part.slice(start, index + 1));
        start = index + 1;
      }
    }
    if (start < part.length) chunks.push(part.slice(start));
  }
  return chunks;
}

function wrap(text, columns, initialIndent = "", subsequentIndent = "") {
  const total = Math.max(10, columns);
  const chunks = splitChunks(text).reverse();
  const lines = [];
  while (chunks.length) {
    const current = [];
    let length = 0;
    const indent = lines.length ? subsequentIndent : initialIndent;
    const room = total - indent.length;
    if (lines.length && chunks[chunks.length - 1].trim() === "") chunks.pop();
    while (chunks.length) {
      const size = chunks[chunks.length - 1].length;
      if (length + size <= room) {
        current.push(chunks.pop());
        length += size;
      } else {
        break;
      }
    }
    if (chunks.length && chunks[chunks.length - 1].length > room) {
      const spaceLeft = room < 1 ? 1 : room - length;
      const chunk = chunks[chunks.length - 1];
      let end = spaceLeft;
      if (chunk.length > spaceLeft) {
        const cut = chunk.slice(0, spaceLeft);
        const hyphen = cut.lastIndexOf("-");
        if (hyphen > 0 && Array.from(cut.slice(0, hyphen)).some((letter) => letter !== "-")) {
          end = hyphen + 1;
        }
      }
      if (end < 1 && !current.length) end = 1;
      current.push(chunk.slice(0, end));
      chunks[chunks.length - 1] = chunk.slice(end);
      length = current.reduce((sum, piece) => sum + piece.length, 0);
    }
    if (current.length && current[current.length - 1].trim() === "") {
      length -= current[current.length - 1].length;
      current.pop();
    }
    if (current.length) lines.push(indent + current.join(""));
  }
  return lines.length ? lines : [""];
}

// الأرقام التي يقرأها إنسان هندية، وما يقرأه آلة يبقى لاتينيا.
const DIGITS = "٠١٢٣٤٥٦٧٨٩";

function arabicDigits(value) {
  return String(value).replace(/[0-9]/g, (digit) => DIGITS.charAt(Number(digit)));
}

function countOf(number, one, two, few, many) {
  if (number === 1) return one;
  if (number === 2) return two;
  if (number >= 3 && number <= 10) return arabicDigits(number) + " " + few;
  return arabicDigits(number) + " " + many;
}

function home(withArt = true) {
  const columns = width();
  if (withArt) {
    for (const line of wordmark(columns)) say(line);
    say();
  }
  for (const line of wrap(TAGLINE, columns)) say(line);
  say();
  say("الأوامر");
  for (const [name, description] of COMMANDS) {
    say("  " + name);
    for (const line of wrap(description, Math.max(10, columns - 6))) {
      say("      " + line);
    }
  }
  say();
  for (const line of wrap("لمزيد عن أي أمر: kuiux install --help", columns)) say(line);
  return OK;
}

function usage(command) {
  for (const line of HELP[command]) say(line);
  return OK;
}

function isSkillRoot(candidate) {
  return fs.existsSync(path.join(candidate, FOLDER, "SKILL.md"));
}

function skillRoot(candidate) {
  if (!candidate) return null;
  const resolved = path.resolve(candidate);
  if (path.basename(resolved) === FOLDER && fs.existsSync(path.join(resolved, "SKILL.md"))) {
    return resolved;
  }
  if (isSkillRoot(resolved)) return path.join(resolved, FOLDER);
  return null;
}

function walkUp(start) {
  let current = path.resolve(start);
  for (;;) {
    const found = skillRoot(current);
    if (found) return found;
    const parent = path.dirname(current);
    if (parent === current) return null;
    current = parent;
  }
}

function findSkill() {
  const chosen = process.env.KUIUX_SKILL_DIR;
  if (chosen) {
    const found = skillRoot(chosen) || walkUp(chosen);
    if (found) return found;
    throw new Error("KUIUX_SKILL_DIR هو " + chosen + "، ولا يوجد فيه " + FOLDER + "/SKILL.md");
  }
  const here = path.resolve(__dirname, "..");
  for (const start of [here, path.join(here, "data"), process.cwd()]) {
    const found = walkUp(start);
    if (found) return found;
  }
  throw new Error(
    "لا يوجد " + FOLDER + "/SKILL.md هنا. شغّل kuiux من نسخة من المستودع، أو اضبط KUIUX_SKILL_DIR"
  );
}

function readSkill() {
  try {
    return findSkill();
  } catch (error) {
    problem(error.message);
    process.exit(USAGE);
  }
}

function section(text, heading) {
  const pattern = new RegExp("^## " + heading.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\s*$", "m");
  const match = pattern.exec(text);
  if (!match) return "";
  const rest = text.slice(match.index + match[0].length);
  const following = /^## /m.exec(rest);
  return (following ? rest.slice(0, following.index) : rest).trim();
}

function readText(file) {
  return fs.readFileSync(file, "utf8");
}

function relPath(root, file) {
  return path.relative(root, file).split(path.sep).join("/");
}

function textFiles(root) {
  const found = [];
  const walk = (directory) => {
    const entries = fs.readdirSync(directory, { withFileTypes: true });
    const folders = entries
      .filter((entry) => entry.isDirectory() && !entry.name.startsWith("."))
      .map((entry) => entry.name)
      .sort();
    const names = entries
      .filter((entry) => !entry.isDirectory())
      .map((entry) => entry.name)
      .sort();
    for (const name of names) {
      if (TEXT.includes(path.extname(name).toLowerCase())) found.push(path.join(directory, name));
    }
    for (const name of folders) walk(path.join(directory, name));
  };
  walk(root);
  return found;
}

function commandList(argv) {
  if (argv.length && ["-h", "--help", "شرح"].includes(argv[0])) return usage("list");
  if (argv.length) {
    problem("kuiux list لا يأخذ شيئا");
    return USAGE;
  }
  const root = readSkill();
  const text = readText(path.join(root, "SKILL.md"));
  const rules = [];
  const rulesBody = section(text, "القواعد");
  const rulePattern = /^\*\*(\d)\. (.+?)\*\*/gm;
  let match;
  while ((match = rulePattern.exec(rulesBody)) !== null) rules.push([match[1], match[2]]);
  const files = [];
  const filesBody = section(text, "الملفات");
  const entryPattern = /^- `([^`]+)` (.+)$/gm;
  while ((match = entryPattern.exec(filesBody)) !== null) {
    files.push([match[1], match[2].split(/\s+/).filter(Boolean).join(" ")]);
  }
  if (!rules.length || !files.length) {
    problem("SKILL.md لم يبق فيه قسم القواعد أو قسم الملفات");
    return USAGE;
  }
  const columns = width();
  say("القواعد");
  for (const [number, title] of rules) {
    for (const line of wrap(title, Math.max(10, columns), "  " + arabicDigits(number) + "  ", "     ")) say(line);
  }
  say();
  say("الملفات");
  for (const [file, what] of files) {
    say("  " + file);
    for (const line of wrap(what, Math.max(10, columns - 6))) say("      " + line);
  }
  return OK;
}

function tables(text) {
  const found = [];
  const heads = [];
  const headingPattern = /^## (.+)$/gm;
  let match;
  while ((match = headingPattern.exec(text)) !== null) {
    heads.push([match[1].trim(), match.index + match[0].length]);
  }
  for (let index = 0; index < heads.length; index += 1) {
    const [heading, start] = heads[index];
    const end = index + 1 < heads.length ? heads[index + 1][1] : text.length;
    const body = text.slice(start, end);
    const rows = [];
    for (const raw of body.split("\n")) {
      const line = raw.trim();
      if (!line.startsWith("|")) {
        if (rows.length) break;
        continue;
      }
      const cells = line.replace(/^\|/, "").replace(/\|$/, "").split("|").map((cell) => cell.trim());
      if (cells.every((cell) => /^[-: ]*$/.test(cell))) continue;
      rows.push(cells);
    }
    if (rows.length) found.push([heading, rows]);
  }
  return found;
}

function hanging(label, text, columns, indent = 4) {
  const head = " ".repeat(indent) + label + ": ";
  return wrap(text, Math.max(10, columns), head, " ".repeat(head.length));
}

function commandFonts(argv) {
  if (argv.length && ["-h", "--help", "شرح"].includes(argv[0])) return usage("fonts");
  if (argv.length) {
    problem("kuiux fonts لا يأخذ شيئا");
    return USAGE;
  }
  const root = readSkill();
  const text = readText(path.join(root, "references", "fonts.md"));
  const sides = tables(text).filter(([heading]) => ["العربية", "اللاتينية"].includes(heading.split("،")[0]));
  if (!sides.length) {
    problem("references/fonts.md لم يبق فيه جدول عربي أو لاتيني");
    return USAGE;
  }
  const columns = width();
  for (const [heading, rows] of sides) {
    say(heading);
    say();
    const labels = rows[0];
    for (const row of rows.slice(1)) {
      say("  " + row[0]);
      for (let index = 1; index < labels.length; index += 1) {
        for (const line of hanging(labels[index], row[index] || "", columns)) say(line);
      }
      say();
    }
  }
  const closing =
    "كل العائلات هنا على جوجل فونتس برخصة مفتوحة. تحقق من الرخصة في صفحة العائلة قبل النشر، وقواعد المزاوجة في references/fonts.md.";
  for (const line of wrap(closing, columns)) say(line);
  return OK;
}

function commandSearch(argv) {
  if (argv.length && ["-h", "--help", "شرح"].includes(argv[0])) return usage("search");
  const words = argv.filter((word) => word !== "--");
  if (!words.length) {
    problem("اكتب كلمة واحدة على الأقل");
    problem("مثال: kuiux search تباعد الأسطر");
    return USAGE;
  }
  const root = readSkill();
  const wanted = words.map((word) => word.toLowerCase());
  let found = 0;
  let files = 0;
  for (const file of textFiles(root)) {
    const hits = [];
    readText(file)
      .split("\n")
      .forEach((line, index) => {
        const plain = line.toLowerCase();
        if (wanted.every((word) => plain.includes(word))) hits.push([index + 1, line.trim()]);
      });
    if (hits.length) {
      files += 1;
      found += hits.length;
      for (const [number, line] of hits) say(relPath(root, file) + ":" + number + ": " + line);
    }
  }
  if (!found) {
    problem("لا سطر فيه كل هذه الكلمات: " + words.join(" "));
    problem("kuiux list يعرض الملفات التي جرى البحث فيها");
    return REFUSED;
  }
  say();
  say(
    countOf(found, "نتيجة واحدة", "نتيجتان", "نتائج", "نتيجة") +
      " في " +
      countOf(files, "ملف واحد", "ملفين", "ملفات", "ملفا") +
      "."
  );
  return OK;
}

function commandInstall(argv) {
  if (argv.length && ["-h", "--help", "شرح"].includes(argv[0])) return usage("install");
  let force = false;
  let target = null;
  for (const argument of argv) {
    if (argument === "-f" || argument === "--force") {
      force = true;
    } else if (argument.startsWith("-")) {
      problem("خيار غير معروف: " + argument);
      problem("الخيار الوحيد هنا هو --force");
      return USAGE;
    } else if (target === null) {
      target = argument;
    } else {
      problem("مجلد واحد فقط: " + argument);
      return USAGE;
    }
  }
  const root = readSkill();
  const resolved = path.resolve(target || ".");
  let stats = null;
  try {
    stats = fs.statSync(resolved);
  } catch (error) {
    stats = null;
  }
  if (!stats || !stats.isDirectory()) {
    problem("لا يوجد مجلد في " + resolved);
    problem("لم يُكتب شيء. مرّر مجلدا موجودا، أو شغّل kuiux install داخل المشروع");
    return USAGE;
  }
  const sourceAgents = path.join(path.dirname(root), "AGENTS.md");
  if (!fs.existsSync(sourceAgents)) {
    problem("ملف AGENTS.md غير موجود بجانب مجلد المهارة");
    problem("لم يُكتب شيء. شغّل kuiux من نسخة كاملة من المستودع");
    return USAGE;
  }
  const folder = path.join(resolved, FOLDER);
  const agents = path.join(resolved, "AGENTS.md");
  const taken = [folder, agents].filter((file) => fs.existsSync(file));
  if (taken.length && !force) {
    for (const file of taken) problem("موجود من قبل: " + file);
    problem("لم يُكتب شيء. kuiux install --force يستبدلها");
    return REFUSED;
  }
  const written = [];
  if (fs.existsSync(folder)) {
    const folderStats = fs.statSync(folder);
    if (folderStats.isDirectory()) {
      fs.rmSync(folder, { recursive: true, force: true });
    } else {
      fs.unlinkSync(folder);
    }
  }
  fs.cpSync(root, folder, { recursive: true });
  fs.copyFileSync(sourceAgents, agents);

  const walk = (directory) => {
    const entries = fs.readdirSync(directory, { withFileTypes: true });
    const folders = entries
      .filter((entry) => entry.isDirectory())
      .map((entry) => entry.name)
      .sort();
    const names = entries
      .filter((entry) => !entry.isDirectory())
      .map((entry) => entry.name)
      .sort();
    for (const name of names) written.push(relPath(resolved, path.join(directory, name)));
    for (const name of folders) walk(path.join(directory, name));
  };
  walk(folder);
  written.push("AGENTS.md");

  say("نُسخ إلى " + resolved);
  for (const file of written) say("  " + file);
  say();
  say(countOf(written.length, "ملف واحد", "ملفان", "ملفات", "ملفا") + ". ابدأ من " + FOLDER + "/SKILL.md.");
  return OK;
}

function version() {
  try {
    return require("../package.json").version;
  } catch (error) {
    return require("../../package.json").version;
  }
}

function main(argv) {
  const args = argv.slice();
  if (!args.length) return home(true);
  if (["-h", "--help", "مساعدة"].includes(args[0])) return home(false);
  if (["-V", "--version", "إصدار"].includes(args[0])) {
    say("kuiux " + version());
    return OK;
  }
  const command = ALIASES[args[0]] || args[0];
  const rest = args.slice(1);
  const handlers = {
    install: commandInstall,
    list: commandList,
    fonts: commandFonts,
    search: commandSearch,
  };
  const handler = handlers[command];
  if (!handler) {
    problem('لا يوجد أمر باسم "' + args[0] + '"');
    problem("kuiux وحده يطبع الأوامر الأربعة");
    return USAGE;
  }
  return handler(rest);
}

module.exports = { main, ART, NAME, ART_WIDTH, width, wrap };

if (require.main === module) {
  process.exitCode = main(process.argv.slice(2));
}
