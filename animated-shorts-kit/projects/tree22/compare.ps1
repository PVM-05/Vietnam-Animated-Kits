$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
function Invoke-VideoCheck {
    & ffmpeg -v error -xerror -y @args
    if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed ($LASTEXITCODE)" }
}
$ref='../tree155/Strangest-Tree-1080p-silent.mp4'
$prev='../tree20/runs/5f521db05454c3b3/visual/Tree-3D.mp4'
$clip='Tree22-Sun.mp4'
$ab='Tree22-Compare.mp4'
foreach($i in 98..175){
    if(!(Test-Path ('final/1a/{0:D6}.png' -f $i))) {throw "Missing frame $i"}
}
Invoke-VideoCheck -framerate 30 -start_number 98 -i 'final/1a/%06d.png' -vframes 78 -vf 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p' -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an -vcodec libx264 -crf 14 -movflags +faststart $clip
$filter="[0:v]scale=468:832,setsar=1[a];[1:v]scale=468:832,setsar=1[b];[2:v]scale=468:832,setsar=1[c];[a][b][c]hstack=inputs=3,pad=1404:884:0:52:color=0x10151F,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='REFERENCE':x=18:y=14:fontsize=22:fontcolor=white,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='TREE 20':x=486:y=14:fontsize=22:fontcolor=white,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='TREE 22   /   GOLDEN SUN':x=954:y=14:fontsize=22:fontcolor=0xffd38f"
Invoke-VideoCheck -ss 3.266666 -i $ref -ss 3.266666 -i $prev -i $clip -filter_complex $filter -vframes 78 -an -vcodec libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart $ab
foreach($n in 98,125,155,169){
    $select="select=eq(n\,$($n-98))"
    Invoke-VideoCheck -i $ab -vf $select -vframes 1 -qscale 2 "Frame-$n.jpg"
}
foreach($file in $clip,$ab){
    Invoke-VideoCheck -i $file -f null -
    ffprobe -v error -show_entries stream=width,height,nb_frames,duration,r_frame_rate $file
}

