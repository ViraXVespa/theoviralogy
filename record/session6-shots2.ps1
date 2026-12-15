$ErrorActionPreference = 'Continue'
$out = 'C:\Users\Vira\Muse\covening-shots'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if (-not (Test-Path $edge)) { $edge = 'C:\Program Files\Microsoft\Edge\Application\msedge.exe' }
$routes = @(
  @{ name = 'home';     url = 'http://localhost:8189/#/' },
  @{ name = 'build';    url = 'http://localhost:8189/#/build' },
  @{ name = 'verify';   url = 'http://localhost:8189/#/verify' },
  @{ name = 'smoke';    url = 'http://localhost:8189/#/smoke' },
  @{ name = 'jobs';     url = 'http://localhost:8189/#/jobs' },
  @{ name = 'coverage'; url = 'http://localhost:8189/#/coverage' },
  @{ name = 'setups';   url = 'http://localhost:8189/#/build?show=setups' }
)
foreach ($r in $routes) {
  $png = Join-Path $out ($r.name + '2.png')
  & $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1600,1000 --virtual-time-budget=60000 --timeout=60000 --screenshot=$png $r.url 2>$null | Out-Null
  Write-Output ("done " + $r.name)
}
Get-ChildItem $out -Filter '*2.png' | Select-Object Name, Length | Format-Table -AutoSize | Out-String
