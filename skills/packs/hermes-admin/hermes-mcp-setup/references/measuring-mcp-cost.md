# Measuring what MCP servers cost on Windows

Everything here only reads. Save a block as a `.ps1` file and run it with `powershell -NoProfile -ExecutionPolicy Bypass -File <path>`. Measure in a quiet moment: every test of a server starts it, and then you measure yourself.

## Run PowerShell from a file, never a quoted one-liner

The terminal here is git-bash. A `powershell -Command "..."` containing `$_`, `$p` or nested
quotes gets its `$` expansions eaten by MSYS path translation before PowerShell sees them, which
surfaces as bogus parser errors like `You must provide a value expression following the '+'`.
Write the script to the scratch dir and invoke it with `-File`.

## Total cost by process kind

```powershell
$all = Get-CimInstance Win32_Process
$tracked = $all | Where-Object { $_.Name -match 'python|node|Hermes' }
foreach ($g in $tracked | Group-Object Name) {
  '{0,-12} {1,4} procs  {2,8} MB' -f $g.Name, $g.Count,
    [math]::Round((($g.Group | Measure-Object WorkingSetSize -Sum).Sum/1MB),1)
}
```

## Group MCP children by server kind

Match the **command line**, not one process name: one logical server can be 2-4 processes.

```powershell
$all = Get-CimInstance Win32_Process
$all | Where-Object { $_.Name -match 'python|node' } | ForEach-Object {
  $c = $_.CommandLine
  if     ($c -match 'mcp-searxng')            { 'searxng' }
  elseif ($c -match 'server-postgres')        { 'postgres' }
  elseif ($c -match 'server-filesystem')      { 'filesystem' }
  elseif ($c -match 'drawio')                 { 'drawio' }
  elseif ($c -match 'everyfile')              { 'everyfile' }
  elseif ($c -match 'github-mcp|server-github'){ 'github' }
  elseif ($c -match 'photocraft|lightcraft|deckcraft') { 'craft' }
  elseif ($c -match '_session_ticket|gateway_client') { 'ticket-helper' }
  elseif ($c -match 'gateway run')            { 'GATEWAY' }
  elseif ($c -match 'npx')                    { 'npx-shim' }
  else { 'other' }
} | Group-Object | ForEach-Object {
  '{0,-15} {1,3} procs  {2,8} MB' -f $_.Name, $_.Count,
    [math]::Round((($_.Group | Measure-Object WorkingSetSize -Sum).Sum/1MB),1)
}
```

## Attribute children to a parent: check against ALL live PIDs

The trap: filtering the candidate parents first (e.g. only `python|node|Hermes`) makes every
child of an `npx` shim look orphaned, because its real parent is `cmd.exe`. That fabricates
hundreds of phantom orphans and a huge fake memory leak. Build the live-PID set from **every**
process, then classify.

```powershell
$all = Get-CimInstance Win32_Process
$live = New-Object System.Collections.Generic.HashSet[int]
foreach ($p in $all) { [void]$live.Add([int]$p.ProcessId) }

$rows = $all | Where-Object { $_.CommandLine -match 'mcp-searxng|server-postgres|server-filesystem|drawio|everyfile|_session_ticket' } | ForEach-Object {
  [pscustomobject]@{
    PID        = $_.ProcessId
    ParentPID  = [int]$_.ParentProcessId
    ParentLive = $live.Contains([int]$_.ParentProcessId)
    ParentName = (Get-Process -Id $_.ParentProcessId -ErrorAction SilentlyContinue).Name
  }
}
"orphaned: " + ($rows | Where-Object { -not $_.ParentLive }).Count
"attached: " + ($rows | Where-Object { $_.ParentLive }).Count
```

Only the `orphaned` count is a leak. Attached children are normal churn.

## Find the owning gateway and its fan-out

One `gateway run` process serves every profile, so its child count is the real fan-out number.

```powershell
$all = Get-CimInstance Win32_Process
$gw = $all | Where-Object { $_.CommandLine -match 'hermes_cli.main gateway run' } | Select-Object -First 1
'gateway PID {0}  {1} MB  started {2}' -f $gw.ProcessId, [math]::Round($gw.WorkingSetSize/1MB,1), $gw.CreationDate
($all | Where-Object { [int]$_.ParentProcessId -eq [int]$gw.ProcessId }).Count
```

A child count near `profiles x servers-per-profile` means eager fan-out across all homes; that
is what `lazy` is supposed to prevent.

## Interpret per-instance cost correctly

Process **count** and memory move in opposite directions here, so never report only one:

| Server transport | Processes per instance | Cost |
|---|---|---|
| `npx` package | `cmd.exe` + `node.exe` wrapper chain | many small procs (~18 MB each) |
| pipx-shimmed python | shim python + real python | 2 procs, ~70 MB combined |
| native exe (`*-cli mcp`) | 1 | ~16 MB |

Deferring servers therefore cuts process count sharply while memory can stay flat: the survivors
load fully instead of half-starting. Say which metric improved.

## The cost that is not MCP

The desktop shell spawns one **session-ticket helper** per profile (`_session_ticket` in the
command line) to populate a cross-profile agent list, and those have no idle timeout: they live
as long as the desktop does. On an install with many profiles this block can rival the MCP
servers, and no `mcp_servers` setting touches it. Measure it separately before promising that
an MCP config change fixes "all agents are open".
