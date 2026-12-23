@echo off
chcp 65001 >nul
cd /d "%~dp0"
git config user.name "g167114005"
git config user.email "G167114005@tmu.edu.tw"
git remote remove origin 2>nul
git remote add origin https://github.com/g167114005/emm-ich-wiki.git
git push -u origin main > publish_log.txt 2>&1
if errorlevel 1 goto fail
echo DONE >> publish_log.txt
echo DONE. You can close this window.
pause
exit /b 0
:fail
echo FAILED >> publish_log.txt
type publish_log.txt
pause
