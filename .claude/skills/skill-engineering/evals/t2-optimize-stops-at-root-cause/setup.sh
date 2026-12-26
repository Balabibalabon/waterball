#!/usr/bin/env bash
# 放進道館一版本的 git-conventional-commit；原稿存成 SKILL.md.txt，才不會被當成另一支 skill
set -eu
mkdir -p my-skills
cp -r "$(dirname "$0")/files/git-conventional-commit" my-skills/
mv my-skills/git-conventional-commit/SKILL.md.txt my-skills/git-conventional-commit/SKILL.md
