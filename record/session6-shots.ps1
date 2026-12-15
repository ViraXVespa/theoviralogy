$ErrorActionPreference = 'Continue'
$out = 'C:\Users\Vira\Muse\covening-shots'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if (-not (Test-Path $edge)) { $edge = 'C:\Program Files\Microsoft\Edge\Application\msedge.exe' }
if (-not (Test-Path $edge)) { Write-Output 'NO-EDGE'; exit 3 }
Write-Output "edge: $edge"
$routes = @(
  @{ name = 'home';     url = 'http://localhost:8189/#/' },
  @{ name = 'build';    url = 'http://localhost:8189/#/build' },
  @{ name = 'verify';   url = 'http://localhost:8189/#/verify' },
  @{ name = 'smoke';    url = 'http://localhost:8189/#/smoke' },
  @{ name = 'jobs';     url = 'http://localhost:8189/#/jobs' },
  @{ name = 'coverage'; url = 'http://localhost:8189/#/coverage' }
)
foreach ($r in $routes) {
  $png = Join-Path $out ($r.name + '.png')
  $dom = Join-Path $out ($r.name + '.html')
  & $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1600,1000 --virtual-time-budget=20000 --screenshot=$png $r.url 2>$null | Out-Null
  & $edge --headless=new --disable-gpu --virtual-time-budget=20000 --dump-dom $r.url 2>$null | Out-File -FilePath $dom -Encoding utf8
  Write-Output ("done " + $r.name)
}
Get-ChildItem $out | Select-Object Name, Length | Format-Table -AutoSize | Out-String
