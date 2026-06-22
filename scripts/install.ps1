$ErrorActionPreference = "Stop"

$Repo = if ($env:OPENSPEC_HERMES_REPO) { $env:OPENSPEC_HERMES_REPO } else { "TheSmuks/openspec-hermes" }
$Ref = if ($env:OPENSPEC_HERMES_REF) { $env:OPENSPEC_HERMES_REF } else { "main" }
$WithOpenSpec = if ($env:WITH_OPENSPEC) { $env:WITH_OPENSPEC } else { "1" }
$BootstrapProject = $env:BOOTSTRAP_PROJECT
$Force = if ($env:FORCE) { $env:FORCE } else { "0" }

$Python = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $Python) { $Python = (Get-Command python3 -ErrorAction SilentlyContinue) }
if (-not $Python) { throw "python or python3 is required" }

$Temp = Join-Path ([System.IO.Path]::GetTempPath()) ("openspec-hermes-" + [System.Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $Temp | Out-Null
try {
    $Archive = Join-Path $Temp "openspec-hermes.zip"
    $Url = "https://github.com/$Repo/archive/$Ref.zip"
    Write-Host "Downloading $Url"
    Invoke-WebRequest -Uri $Url -OutFile $Archive
    Expand-Archive -Path $Archive -DestinationPath $Temp
    $Src = Get-ChildItem -Path $Temp -Directory | Where-Object { $_.Name -like "openspec-hermes-*" } | Select-Object -First 1
    if (-not $Src) { throw "Could not find extracted openspec-hermes directory" }

    $Args = @((Join-Path $Src.FullName "scripts/install.py"))
    if ($WithOpenSpec -ne "0") { $Args += "--with-openspec" }
    if ($BootstrapProject) { $Args += @("--bootstrap-project", $BootstrapProject) }
    if ($Force -eq "1") { $Args += "--force" }

    & $Python.Source @Args
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
finally {
    Remove-Item -Recurse -Force $Temp -ErrorAction SilentlyContinue
}
