$out = 'C:\Users\Vira\Muse\covening-shots'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$log = Join-Path $out 'edge-probe.log'
& $edge --headless=new --disable-gpu --window-size=1600,1000 --virtual-time-budget=60000 --timeout=60000 --screenshot=(Join-Path $out 'probeq.png') 'http://localhost:8189/#/' 2>&1 | Out-File -FilePath $log -Encoding utf8
Write-Output ("whoami: " + (whoami))
Write-Output ("session: " + (Get-Process -Id $PID).SessionId)
Get-Item (Join-Path $out 'probeq.png') | Select-Object Length | Out-String
Get-Content $log | Select-Object -First 5
