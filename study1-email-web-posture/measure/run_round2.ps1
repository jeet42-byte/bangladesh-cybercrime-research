# Study 1 Round 2 Runner (Pre-registered 14-28 day repeat window: 17-31 Dec 2026)
# Usage: Run on or after 17 Dec 2026 18:35 BDT from PowerShell:
#   powershell -ExecutionPolicy Bypass -File ".\run_round2.ps1"

$ErrorActionPreference = "Stop"
$MeasureDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Py = Resolve-Path (Join-Path $MeasureDir "..\..\..\backend\.venv\Scripts\python.exe")
$FrameDir = Resolve-Path (Join-Path $MeasureDir "..\frame")

# Safety guard: enforce pre-registered >= 14 day window after Round 1 (3 Dec 2026 18:30 BDT)
$WindowStart = [datetime]::Parse("2026-12-17T18:30:00+06:00")
$WindowEnd   = [datetime]::Parse("2026-12-31T23:59:59+06:00")
$Now = Get-Date
if ($Now -lt $WindowStart) {
    Write-Warning "Current time ($Now) is before pre-registered Round 2 window start ($WindowStart)."
    exit 1
}
if ($Now -gt $WindowEnd) {
    Write-Warning "Current time ($Now) is after 31 Dec 2026 (28 days); log date in Protocol §11 if running late."
}

Push-Location $MeasureDir
try {
    Write-Host "[1/5] Running passive Round 2 measurement across 322 institutions (resumable)..."
    & $Py measure.py `
        (Join-Path $FrameDir "frame_FIN_v2.csv") `
        (Join-Path $FrameDir "frame_GOV_v2.csv") `
        (Join-Path $FrameDir "frame_EDU_v2.csv") `
        --round 2

    Write-Host "[2/5] Computing Round 2 outcomes (results_2.csv)..."
    & $Py outcomes.py raw\2

    Write-Host "[3/5] Running aggregate analysis + Round 1 vs Round 2 stability (kappa, McNemar)..."
    & $Py analyse.py results_1.csv results_benchmark.csv --round2 results_2.csv

    Write-Host "[4/5] Running outcome & analysis test functions..."
    & $Py -c "import test_outcomes, test_analyse; o=[f for f in dir(test_outcomes) if f.startswith('test_')]; a=[f for f in dir(test_analyse) if f.startswith('test_')]; [getattr(test_outcomes, f)() for f in o]; [getattr(test_analyse, f)() for f in a]; print(f'PASSED: test_outcomes ({len(o)}), test_analyse ({len(a)})')"

    Write-Host "[5/5] Done. Aggregate Round 2 stability written to analysis\tables.md and summary.json."
}
finally {
    Pop-Location
}
