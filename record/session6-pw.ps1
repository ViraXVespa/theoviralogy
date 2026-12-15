$py = @'
from playwright.sync_api import sync_playwright
import sys

routes = [
    ("home", "http://localhost:8189/#/"),
    ("build", "http://localhost:8189/#/build"),
    ("verify", "http://localhost:8189/#/verify"),
    ("smoke", "http://localhost:8189/#/smoke"),
    ("coverage", "http://localhost:8189/#/coverage"),
    ("jobs", "http://localhost:8189/#/jobs"),
]
out = r"C:\Users\Vira\Muse\covening-shots"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1600, "height": 1000})
    for name, url in routes:
        try:
            pg.goto(url)
            pg.wait_for_timeout(6000)
            pg.screenshot(path=out + "\\pw-" + name + ".png")
            txt = pg.evaluate("() => document.body.innerText.slice(0, 3000)")
            with open(out + "\\pw-" + name + ".txt", "w", encoding="utf-8") as f:
                f.write(txt)
            print("ok", name)
        except Exception as e:
            print("FAIL", name, e)
    b.close()
print("DONE")
'@
$path = 'C:\Users\Vira\Muse\covening-shots\pw-shots.py'
[IO.File]::WriteAllText($path, $py, (New-Object System.Text.UTF8Encoding $false))
& 'C:\Users\Vira\Muse\studio-DepthDriver\.venv\Scripts\python.exe' $path 2>&1 | Out-String
Get-ChildItem 'C:\Users\Vira\Muse\covening-shots' -Filter 'pw-*' | Select-Object Name, Length | Format-Table -AutoSize | Out-String
