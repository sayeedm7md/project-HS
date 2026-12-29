@echo off
setlocal
cd /d "%~dp0"
title Project HS prompt reviews
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "HS_SCRIPT=%~dp0Start-HS.cmd"
set "HS_START=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\Project HS reviews.lnk"
if /i "%~1"=="shared-watch" goto live
echo Project HS -- local subscription review watcher
echo [1] Check accounts and start reviews
echo [2] Monitor only, no AI calls
echo [3] Open local reports and event log
echo [4] Disable automatic startup
echo [5] Review component search method once and publish to GitHub (up to 6 turns)
echo [6] Watch GitHub handoffs and publish Claude and Codex replies
choice /c 123456 /n /m "Choose 1-6: "
if errorlevel 6 goto handoff
if errorlevel 5 goto components
if errorlevel 4 goto remove
if errorlevel 3 goto reports
if errorlevel 2 goto monitor
where git >nul 2>nul || goto missing
python -c "import sys;sys.exit(sys.version_info < (3,10))" || goto missing
where codex >nul 2>nul || goto missing
where claude >nul 2>nul || goto missing
git ls-remote --exit-code origin refs/heads/claude/project-thread-kh2kzb || goto failed
call codex login status || call codex login
call claude auth status --text || call claude auth login --claudeai
python -I tools\hs_coordinator.py --doctor || goto failed
echo Uses your signed-in plans, subject to provider limits and any enabled overages.
echo Sends the latest prompt, matching request, handoff, recent session log and reviews to both providers.
echo Up to 6 agent turns per new prompt/request pair. Writes both replies and status to GitHub docs/session_log.md for all repo readers.
choice /m "Enable live reviews and GitHub publishing"
if errorlevel 2 exit /b
choice /m "Also start automatically at Windows sign-in"
if errorlevel 2 goto live
powershell.exe -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:HS_START);$s.TargetPath=$env:HS_SCRIPT;$s.Arguments='shared-watch';$s.WorkingDirectory=(Get-Location).Path;$s.WindowStyle=7;$s.Save()" || goto failed
:live
echo Checking GitHub every minute. Press Ctrl+C to stop.
python -I tools\hs_coordinator.py --live --publish
goto end
:components
echo Sends docs/component_search.md, .csv and component_queries.csv to both signed-in plans. Usage limits apply.
python -I tools\hs_coordinator.py --components --live --publish --once
goto end
:handoff
echo Sends the active handoff and its listed source documents to both signed-in plans.
echo Publishes replies to GitHub docs/session_log.md. Usage limits apply.
python -I tools\hs_coordinator.py --handoff --doctor || goto failed
python -I tools\hs_coordinator.py --handoff --live --publish
goto end
:monitor
python -I tools\hs_coordinator.py
goto end
:reports
start "" explorer.exe "%~dp0.git\hs-coordinator"
exit /b
:remove
if exist "%HS_START%" del "%HS_START%"
echo Startup disabled. Stop any open watcher window with Ctrl+C.
goto end
:missing
echo Install missing prerequisites and reopen this launcher. See docs\windows_reviews.md
echo winget install --id Git.Git -e
echo winget install --id Python.Python.3.12 -e
echo winget install --id OpenJS.NodeJS.LTS -e
echo npm install -g @openai/codex @anthropic-ai/claude-code
goto end
:failed
echo Check GitHub access and sign in with ChatGPT and Claude subscription accounts.
echo See docs\windows_reviews.md for help.
:end
pause
