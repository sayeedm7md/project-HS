$p = $PSScriptRoot
cmd /c "`"$env:APPDATA\npm\codex.cmd`" exec --skip-git-repo-check -m gpt-6.3-astra -c model_reasoning_effort=high -c approval_policy=never -s workspace-write -C `"$p`" -o `"$p\gpt_last2.txt`" - < `"$p\gpt_prompt2.txt`" > `"$p\gpt_run2.log`" 2>&1"
