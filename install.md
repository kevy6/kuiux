# Install

The shortest route is the command line: `pip install git+https://github.com/kevy6/webdesign-skill` puts `kuiux` on the path, and `kuiux install .` copies the folder and `AGENTS.md` into the project. The four below are for when you are pasting into a tool by hand.

Four ways a tool takes instructions. Pick the one yours uses. If you are not sure, use the third: the portable file always works.

## 1. A skills or rules directory

Some tools read a directory of skill or rule files from the project root, usually a dot folder whose name is in the tool's own documentation.

- Copy the whole `webdesign-skill/` folder into that directory.
- Copy nothing else. `webdesign.md`, `AGENTS.md` and `install.md` are for the other three routes.
- This route gets everything: the rules, the process, the worksheet, the reference files and the example page.

## 2. A root AGENTS.md

The most common convention: a file named `AGENTS.md` at the top of a project, read automatically by tools that look for project instructions.

- Copy `AGENTS.md` to the project root.
- Copy `webdesign-skill/` into the project as well, because the file points at it and the pointers are dead ends without it.
- If the project already has an `AGENTS.md`, paste the sections in rather than replacing the file. Another tool may depend on what is already there.

## 3. A custom instructions box

The box in the settings of a chat tool, where you describe how you want answers.

- Paste `webdesign.md`. It carries the six rules, the twenty two rules that change the most decisions, the order of work, the two tests, the twenty four marks, and a list of what to read next.
- The files it names live in `webdesign-skill/`. Where a line points at one and the tool cannot open files, take the nearest thing you can see: your own reference, your own notes, or the browser in front of you. The line is a step, not a dead end.
- It is about 115 lines. If the box has a hard character limit, paste the six rules and the twenty two rules and drop the rest, and keep `webdesign-skill/` in the project for the detail.

## 4. A system prompt

For a tool that takes a system prompt directly.

- Paste `webdesign.md` at the top, before the task.
- If the budget is tight, paste the six rules and the two tests, and point at `webdesign-skill/SKILL.md` for the rest.
- A system prompt that can also read files should read `webdesign-skill/SKILL.md` and use the portable file as a summary, not as the whole thing.

## Keeping the two built files in step

`webdesign.md` and `AGENTS.md` are built from the folder, so they cannot drift from it.

    python3 build.py

Run it from the folder that holds `webdesign-skill/`. It reads `SKILL.md`, `taste.md` and `anti-patterns.md` and rewrites both files. No dependencies, standard library only.

It fails loudly if a section, a rule title or the rule count has changed, so a stale file cannot be produced silently. Editing `webdesign.md` or `AGENTS.md` by hand is pointless: the next run overwrites it.

## One thing to do after installing

Open `webdesign-skill/examples/hero.html` in a browser. A real page teaches the rules faster than the rules do, and it is the quickest way to see what "depth" and "one motion" mean here.
