param(
    [switch]$DryRun,
    [switch]$Gate,
    [switch]$Build,
    [switch]$Release,
    [switch]$IncludeTest,
    [switch]$SyncBuiltin,
    [switch]$VerboseOutput,
    [string]$Dest
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$nodeScript = Join-Path $scriptDir "sync-packages.mjs"

$nodeArgs = @($nodeScript)
if ($DryRun) { $nodeArgs += "--dry-run" }
if ($Gate) { $nodeArgs += "--gate" }
if ($Build) { $nodeArgs += "--build" }
if ($Release) { $nodeArgs += "--release" }
if ($IncludeTest) { $nodeArgs += "--include-test" }
if ($SyncBuiltin) { $nodeArgs += "--sync-builtin" }
if ($VerboseOutput) { $nodeArgs += "--verbose" }
if ($Dest) { $nodeArgs += @("--dest", $Dest) }

& node @nodeArgs
exit $LASTEXITCODE
