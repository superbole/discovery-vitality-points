---
name: build-all-devices
description: Build the Discovery Vitality Points data field for every supported device (edge840, edge530, fr745, fenix5xplus) and report pass/fail per device with compiler errors for any failures. Use before committing a source change, or whenever a change needs to be verified across all target devices, not just the one being actively tested.
---

# Build all devices

`build.ps1` only builds one device at a time. This project supports four
(`edge840`, `edge530`, `fr745`, `fenix5xplus` - see CLAUDE.md / AGENTS.md),
and CLAUDE.md's safety rule is "keep changes small; compile frequently" -
that means all four, not just whichever one is on the simulator right now.

## Steps

Run the PowerShell tool with this loop (adjust the device list only if
manifest.xml's supported-device list has changed):

```powershell
$devices = @("edge840", "edge530", "fr745", "fenix5xplus")
$results = @()
foreach ($d in $devices) {
    $out = & .\build.ps1 -Device $d -KeyPath .\developer_key.der -OutFile "bin\_verify_$d.prg" 2>&1
    $ok = $LASTEXITCODE -eq 0
    $results += [pscustomobject]@{ Device = $d; Ok = $ok; Output = ($out -join "`n") }
}
Remove-Item bin\_verify_*.prg -ErrorAction SilentlyContinue
$results | ForEach-Object {
    if ($_.Ok) { Write-Host "$($_.Device): OK" }
    else { Write-Host "$($_.Device): FAILED"; Write-Host $_.Output }
}
```

Report a short table (device -> pass/fail) and include the compiler output
verbatim for any device that failed. Do not leave `bin\_verify_*.prg` files
behind - the cleanup line above removes them.
