param([Parameter(Mandatory=$true)][string]$Run)
$ErrorActionPreference = 'Stop'
$Run = (Resolve-Path -LiteralPath $Run).Path
$plan = Get-Content -LiteralPath (Join-Path $Run 'plan.json') -Encoding utf8 -Raw | ConvertFrom-Json
$voice = New-Object -ComObject SAPI.SpVoice
$token = New-Object -ComObject SAPI.SpObjectToken
$token.SetId('HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices\Tokens\MSTTS_V110_viVN_An')
$voice.Voice = $token
$work = Join-Path $Run 'local_an'
New-Item -Path $work -ItemType Directory -Force | Out-Null
$parts = @()
foreach ($scene in $plan.scenes) {
    foreach ($beat in $scene.beats) {
        $base = Join-Path $work ([string]($scene.start+$beat.first))
        $length = [double]$beat.frames/$plan.fps
        $samples = [math]::Round(48000*$length)
        $line = $beat.line -replace '\[\[|\]\]', ''
        if ($line) {
            $stream = New-Object -ComObject SAPI.SpFileStream
            $stream.Open("$base.raw.wav",3,$false)
            try {
                $voice.AudioOutputStream = $stream
                [void]$voice.Speak($line,16)
            } finally { $stream.Close() }
            $dur = [double](ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$base.raw.wav")
            if ($dur -le 0) { throw "Invalid speech at $base" }
            $rate = [math]::Max(0.9,$dur/($length-0.04))
            if ($rate -gt 1.25) { throw "Extend beat at $base before generating speech" }
            $speed = $rate.ToString('F6',[cultureinfo]::InvariantCulture)
            ffmpeg -y -v error -i "$base.raw.wav" -af "atempo=$speed,aresample=48000,apad,atrim=end_sample=$samples" -ac 1 "$base.wav"
        } else {
            ffmpeg -y -v error -f lavfi -i 'anullsrc=r=48000:cl=mono' -af "atrim=end_sample=$samples" "$base.wav"
        }
        if ($LASTEXITCODE) {throw "Speech conversion failed at $base"}
        $parts += "file '$([IO.Path]::GetFileName($base)).wav'"
    }
}
$parts | Set-Content -LiteralPath "$work/parts.txt" -Encoding ascii
ffmpeg -y -v error -f concat -i "$work/parts.txt" "$work/an.wav"
if ($LASTEXITCODE) {throw 'Speech assembly failed'}
Write-Output "$work/an.wav"
