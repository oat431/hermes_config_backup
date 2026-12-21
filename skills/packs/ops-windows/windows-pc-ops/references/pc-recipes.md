# PC recipes

Tested on Panomete's laptop in September 2026. Interface name, versions and paths may differ elsewhere.

## Point the PC at another DNS server

Needs elevation. Use the interface name shown by `netsh interface show interface`.

```powershell
netsh interface ipv4 set dnsservers name="Ethernet" source=static address=<server-lan-ip> register=primary validate=no
netsh interface ipv4 add dnsservers name="Ethernet" address=1.1.1.1 index=2 validate=no
netsh interface ipv6 set dnsservers name="Ethernet" source=static address=<server-ipv6> register=primary validate=no
ipconfig /flushdns
```

Set **both** families: Windows prefers IPv6 DNS from the router, so an IPv4-only change can have no effect. Undo each with `source=dhcp`.

Check with `Resolve-DnsName doubleclick.net` (blocked: `0.0.0.0` or `::`) and `Resolve-DnsName example.com` (real address).

## Run several elevated commands with one prompt

Put them in a `.bat`, one per line, each appending to a log file. Then:

```powershell
Start-Process -FilePath 'C:/path/to/steps.bat' -Verb RunAs -Wait
```

Read the log. No log means the prompt was declined or the script failed. The launcher can time out while the elevated part still finishes.

## Remove an MSI program

Raw `msiexec /X{GUID} /qn` without elevation fails at once with exit code 67 and no prompt. The GUID is in the program's `UninstallString` registry value.

```powershell
Start-Process msiexec.exe -ArgumentList '/X{GUID}','/qn','/norestart' -Verb RunAs -Wait
```

Then check that its name is gone from all three uninstall keys (HKLM, WOW6432Node, HKCU).

## Python, uv and pipx

- `type -a python3` in Git Bash shows which one wins. An MSYS2 build answers with a `ucrt64` path.
- `PIPX_DEFAULT_PYTHON` points `pipx` at the python.org interpreter. `py -0p` lists the native ones.
- To fix PATH, put the python.org folder and its `Scripts` before MSYS2 in the **user** PATH, after saving a copy. MSYS2's own terminals still put theirs first, by design.

## Encrypting data drives on a Home edition

Device Encryption covers the system drive. For other volumes, `manage-bde -on <drive>:` works on some Home builds and fails on others; VeraCrypt is the fallback. The system drive matters most if the laptop is stolen. Panomete runs all of this, because it creates recovery keys.

## Heat and fan noise on the gaming laptop

- Quiet first: the vendor's *Auto* mode, a frame-rate cap in the NVIDIA app, and the rear edge raised.
- Don't suggest new thermal paste while the machine is new.
