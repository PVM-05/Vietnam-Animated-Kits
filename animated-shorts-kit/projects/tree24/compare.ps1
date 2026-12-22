$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
function Invoke-VideoCheck {
    & ffmpeg -v error -xerror -y @args
    if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed ($LASTEXITCODE)" }
}
$ref='../tree155/Strangest-Tree-1080p-silent.mp4'
$prev='../tree23/Tree23-Sun.mp4'
$clip='Tree24-Weight.mp4'
$ab='Tree24-Compare.mp4'
foreach($i in 0..175){
    if(!(Test-Path ('master/1a/{0:D6}.png' -f $i))) {throw "Missing frame $i"}
}
Invoke-VideoCheck -framerate 30 -start_number 0 -i 'master/1a/%06d.png' -vframes 176 -vf 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p' -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an -vcodec libx264 -crf 14 -movflags +faststart $clip
$filter="[0:v]scale=468:832,setsar=1[a];[1:v]scale=468:832,setsar=1[b];[2:v]scale=468:832,setsar=1[c];[a][b][c]hstack=inputs=3,pad=1404:884:0:52:color=0x10151F,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='REFERENCE':x=18:y=14:fontsize=22:fontcolor=white,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='TREE 23':x=486:y=14:fontsize=22:fontcolor=white,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='TREE 24    /    MOTION':x=954:y=14:fontsize=22:fontcolor=0xffd38f"
Invoke-VideoCheck -ss 3.266666 -i $ref -i $prev -ss 3.266666 -i $clip -filter_complex $filter -vframes 78 -an -vcodec libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart $ab
foreach($n in 98,125,155,169){
    $select="select=eq(n\,$($n-98))"
    Invoke-VideoCheck -i $ab -vf $select -vframes 1 -qscale 2 "Frame-$n.jpg"
}
$slow='Tree24-Acting.mp4'
Invoke-VideoCheck -i $clip -filter_complex "[0:v]split=2[a][b];[a]trim=start_frame=0:end_frame=44,setpts=PTS-STARTPTS[c];[b]trim=start_frame=78:end_frame=112,setpts=PTS-STARTPTS[d];[c][d]concat=n=2:v=1:a=0,setpts=2*PTS[out]" -map '[out]' -r 15 -fps_mode cfr -an -vcodec libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart $slow
foreach($file in $clip,$ab,$slow){
    Invoke-VideoCheck -i $file -f null -
    ffprobe -v error -show_entries stream=width,height,nb_frames,duration,r_frame_rate $file
}

