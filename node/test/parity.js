#!/usr/bin/env node
"use strict";

// اختبار التطابق: يشغّل نسخة بايثون ونسخة Node بالأمر نفسه، ويقارن
// ما خرج من كل منهما حرفا بحرف، ورمز الخروج، وما كُتب على القرص.

const { spawnSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const root = path.resolve(__dirname, "..", "..");
const nodeBin = path.join(root, "node", "bin", "kuiux.js");
const failures = [];
let checked = 0;

function run(command, args, cwd, columns) {
  const env = Object.assign({}, process.env);
  if (columns === null) {
    delete env.COLUMNS;
  } else {
    env.COLUMNS = String(columns);
  }
  const result = spawnSync(command, args, { cwd, env, encoding: "utf8" });
  return {
    stdout: result.stdout || "",
    stderr: result.stderr || "",
    code: result.status,
  };
}

function python(args, cwd, columns) {
  const env = ["-m", "kuiux"].concat(args);
  return run(process.env.PYTHON || "python3", env, cwd || root, columns);
}

function node(args, cwd, columns) {
  return run(process.execPath, [nodeBin].concat(args), cwd || root, columns);
}

function compare(label, args, columns = null, cwd = root) {
  checked += 1;
  const left = python(args, cwd, columns);
  const right = node(args, cwd, columns);
  const diffs = [];
  if (left.stdout !== right.stdout) diffs.push("stdout");
  if (left.stderr !== right.stderr) diffs.push("stderr");
  if (left.code !== right.code) diffs.push("exit " + left.code + " != " + right.code);
  if (diffs.length) {
    failures.push({
      label,
      args: args.join(" "),
      columns,
      diffs,
      python: left,
      node: right,
    });
  }
  return { left, right };
}

const commands = [
  [],
  ["-h"],
  ["--help"],
  ["مساعدة"],
  ["-V"],
  ["--version"],
  ["إصدار"],
  ["list"],
  ["list", "--help"],
  ["list", "زائد"],
  ["قائمة"],
  ["fonts"],
  ["fonts", "--help"],
  ["fonts", "زائد"],
  ["خطوط"],
  ["search", "--help"],
  ["search"],
  ["search", "تباعد"],
  ["search", "تباعد", "الأسطر"],
  ["search", "الخط"],
  ["search", "خط"],
  ["search", "لا_كلمة_كهذه_في_المهارة"],
  ["search", "--", "اللون"],
  ["بحث", "الأزرار"],
  ["install", "--help"],
  ["install", "/مجلد/لا/يوجد"],
  ["install", "--force", "/مجلد/لا/يوجد"],
  ["install", "مجلد", "ثان"],
  ["install", "--خيار"],
  ["تثبيت", "--help"],
  ["لايوجد"],
  ["لايوجد", "--help"],
];

for (const columns of [null, 20, 40, 60, 80, 96, 120, 200]) {
  for (const args of commands) {
    compare("أمر", args, columns);
  }
}

// التثبيت: مجلدان مؤقتان، ونفس الناتج بعد استبدال المسار.
const first = fs.mkdtempSync(path.join(os.tmpdir(), "kuiux-py-"));
const second = fs.mkdtempSync(path.join(os.tmpdir(), "kuiux-js-"));

function tree(directory) {
  const files = [];
  const walk = (current) => {
    for (const entry of fs.readdirSync(current, { withFileTypes: true }).sort((a, b) => (a.name < b.name ? -1 : 1))) {
      const full = path.join(current, entry.name);
      if (entry.isDirectory()) walk(full);
      else files.push([path.relative(directory, full).split(path.sep).join("/"), fs.readFileSync(full)]);
    }
  };
  walk(directory);
  return files;
}

checked += 1;
const pyInstall = python(["install", first], root, 80);
const jsInstall = node(["install", second], root, 80);
const normal = (text, directory) => text.split(directory).join("TARGET");
if (
  normal(pyInstall.stdout, first) !== normal(jsInstall.stdout, second) ||
  normal(pyInstall.stderr, first) !== normal(jsInstall.stderr, second) ||
  pyInstall.code !== jsInstall.code
) {
  failures.push({
    label: "التثبيت في مجلد جديد",
    args: "install TARGET",
    columns: 80,
    diffs: ["output"],
    python: pyInstall,
    node: jsInstall,
  });
}

checked += 1;
const pyFiles = tree(first);
const jsFiles = tree(second);
const names = (files) => files.map(([name]) => name).join("\n");
if (names(pyFiles) !== names(jsFiles)) {
  failures.push({
    label: "الملفات المثبتة",
    args: "install TARGET",
    columns: 80,
    diffs: ["tree"],
    python: { stdout: names(pyFiles), stderr: "", code: 0 },
    node: { stdout: names(jsFiles), stderr: "", code: 0 },
  });
} else {
  for (let index = 0; index < pyFiles.length; index += 1) {
    checked += 1;
    if (!pyFiles[index][1].equals(jsFiles[index][1])) {
      failures.push({
        label: "محتوى " + pyFiles[index][0],
        args: "install TARGET",
        columns: 80,
        diffs: ["content"],
        python: { stdout: "", stderr: "", code: 0 },
        node: { stdout: "", stderr: "", code: 0 },
      });
    }
  }
}

// التثبيت فوق مجلد موجود: مرة بلا --force، ومرة به.
checked += 1;
const pyAgain = python(["install", first], root, 80);
const jsAgain = node(["install", second], root, 80);
if (normal(pyAgain.stderr, first) !== normal(jsAgain.stderr, second) || pyAgain.code !== jsAgain.code) {
  failures.push({
    label: "التثبيت فوق موجود",
    args: "install TARGET",
    columns: 80,
    diffs: ["output"],
    python: pyAgain,
    node: jsAgain,
  });
}

checked += 1;
const pyForce = python(["install", "--force", first], root, 80);
const jsForce = node(["install", "--force", second], root, 80);
if (normal(pyForce.stdout, first) !== normal(jsForce.stdout, second) || pyForce.code !== jsForce.code) {
  failures.push({
    label: "التثبيت مع --force",
    args: "install --force TARGET",
    columns: 80,
    diffs: ["output"],
    python: pyForce,
    node: jsForce,
  });
}

// الأنبوب الذي يُغلق قبل نهاية الخرج: كلاهما يخرج بلا خطأ ولا أثر.
const pipeEnv = Object.assign({}, process.env);
delete pipeEnv.COLUMNS;
const pipeCommands = [
  JSON.stringify(process.env.PYTHON || "python3") + " -m kuiux fonts | head -2",
  JSON.stringify(process.execPath) + " " + JSON.stringify(nodeBin) + " fonts | head -2",
];
for (const command of pipeCommands) {
  checked += 1;
  const result = spawnSync("bash", ["-o", "pipefail", "-c", command], {
    cwd: root,
    env: pipeEnv,
    encoding: "utf8",
  });
  const stderr = (result.stderr || "").trim();
  if (result.status !== 0 || stderr !== "") {
    failures.push({
      label: "الأنبوب المغلق مبكرا",
      args: "fonts | head -2",
      columns: null,
      diffs: ["exit " + result.status + ", stderr " + JSON.stringify(stderr.slice(0, 200))],
      python: { stdout: "", stderr: "", code: 0 },
      node: { stdout: "", stderr: "", code: 0 },
    });
  }
}

fs.rmSync(first, { recursive: true, force: true });
fs.rmSync(second, { recursive: true, force: true });

if (failures.length) {
  process.stderr.write("فشل التطابق في " + failures.length + " من " + checked + " مقارنة\n\n");
  for (const failure of failures.slice(0, 5)) {
    process.stderr.write("--- " + failure.label + ": kuiux " + failure.args + " (COLUMNS=" + failure.columns + ")\n");
    process.stderr.write("    اختلف: " + failure.diffs.join("، ") + "\n");
    process.stderr.write("    بايثون: " + JSON.stringify(failure.python).slice(0, 400) + "\n");
    process.stderr.write("    Node:   " + JSON.stringify(failure.node).slice(0, 400) + "\n\n");
  }
  process.exitCode = 1;
} else {
  process.stdout.write("تطابق تام: " + checked + " مقارنة بين بايثون وNode، بلا فرق واحد.\n");
  process.exitCode = 0;
}
