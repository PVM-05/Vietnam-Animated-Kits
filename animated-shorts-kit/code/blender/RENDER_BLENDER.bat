@echo off
cd /d "%~dp0"
echo ===== PVM Blender 5.x EEVEE 2x Supersampled Pipeline (Ricks Clips Look-Dev) =====
set "LAST=449"
set "NAME=pvm_video"
set "ASPECT=9:16"
set "SCALE=2"
set "SAMPLES=16"
set "FRAMES_DIR=frames_toon"
set "LOOK_ARG="
if /i "%~1"=="--pbr" (
  set "FRAMES_DIR=frames_pbr"
  set "LOOK_ARG=--pbr"
)

if "%ASPECT%"=="9:16" (
  set "OUT_W=1080"
  set "OUT_H=1920"
) else (
  set "OUT_W=1920"
  set "OUT_H=1080"
)

where ffmpeg >nul 2>nul || (echo ffmpeg is missing. & pause & exit /b 1)
where python >nul 2>nul || (echo Python is missing. & pause & exit /b 1)
set "BL="
for /d %%D in ("C:\Program Files\Blender Foundation\*") do if exist "%%~D\blender.exe" set "BL=%%~D\blender.exe"
if exist "C:\Blender\blender.exe" set "BL=C:\Blender\blender.exe"
if not defined BL for /f "delims=" %%B in ('where blender 2^>nul') do set "BL=%%B"
if not defined BL (echo Could not find Blender. & pause & exit /b 1)
echo Using Blender: "%BL%"

python build.py
if not exist data\frames.json (
  where node >nul 2>nul || (echo Node.js is missing. & pause & exit /b 1)
  echo Exporting characters and cameras... & node export.mjs data
)

echo Step 1/2: rendering frames 0-%LAST% at %SCALE%x supersampling (EEVEE, %SAMPLES% samples, resumable)...
"%BL%" -b -P scene.py -- %LOOK_ARG% --data data --out "%FRAMES_DIR%" --frames 0-%LAST% --aspect %ASPECT% --engine EEVEE --scale %SCALE% --samples %SAMPLES% --resume
if errorlevel 1 exit /b 1
if not exist "%FRAMES_DIR%\f%LAST%.jpg" (echo. & echo RENDER STOPPED EARLY. Re-run this file to resume. & pause & exit /b 1)

if not exist Rendered mkdir Rendered
set "OUT=Rendered\%NAME%.mp4"
set /a N=1
:find
if not exist "%OUT%" goto go
set /a N+=1
set "OUT=Rendered\%NAME%_v%N%.mp4"
goto find
:go

echo Step 2/2: Lanczos downscale (%OUT_W%x%OUT_H%) + crisp un-bloomed faces + captions + sound -^> %OUT%
ffmpeg -y -framerate 30 -i "%FRAMES_DIR%\f%%04d.jpg" -i mix.wav ^
  -filter_complex "[0:v]scale=%OUT_W%:%OUT_H%:flags=lanczos,format=yuv420p,ass=captions.ass:fontsdir='../public/fonts'[v]" ^
  -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart "%OUT%"
echo Done: %OUT%
pause
