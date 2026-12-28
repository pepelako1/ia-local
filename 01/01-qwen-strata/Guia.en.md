[Español](Guia.md) · **English**

# Inside PC Lab · 01 — Qwen4 from an empty folder

On Windows x64, open PowerShell with your usual user account. The lab uses an RTX 2080 Ti expanded to 22 GiB and 24 GiB of RAM. Strata warns that the RAM is below the recommended 32 GB on this machine. If the plan does not fit, stop and switch profiles. The plan estimates about 27.2 GB. The isolated preparation also downloaded 0.89 GB of vision even though the test is text-only. It also accounts for the engine, extraction, and conversion to GGUF. Here we start with 77 GB free.

## 1. Download and verify the package

[Reference version on GitHub](https://github.com/Niko1221/Strata/releases/tag/v0.2.41). The control package carries a different number. Use a new folder. If one already exists, the example stops to avoid overwriting it.

~~~powershell
$raiz = 'C:\IA\Curso-Strata'
if (Test-Path $raiz) { throw 'Elige una carpeta vacía nueva' }
New-Item -ItemType Directory -Path $raiz -ErrorAction Stop
Set-Location $raiz
$url = 'https://github.com/Niko1221/Strata/releases/download/v0.2.41/strata-control-0.1.93-windows-x86_64.zip'
curl.exe -fL -o control.zip $url
if ($LASTEXITCODE -ne 0) { throw 'Descarga incompleta' }
if ((Get-FileHash .\control.zip -Algorithm SHA256).Hash -ne '837af644822d3b7ce0fd92d50ce27867bf37b4dcb275dc14329c38dbe2f618e2') { throw 'Revisa la versión y el SHA-256' }
Expand-Archive .\control.zip -DestinationPath .\Strata
Set-Location .\Strata
.\bin\strata.cmd --version
~~~

## 2. Simulate first

Keep the same window open. Each argument from the plan is reused when launching the model. If you already use Strata in that Windows profile, do this exercise in another clean profile to keep the launcher state separate. Do not stop a shared service.

~~~powershell
$opciones = @('--family','qwen4-35b-a3b','--model','compact','--context','32k','--vision','off','--parallel','1','--access','local','--port','18352','--data-dir',"$raiz\Datos")
.\bin\strata.cmd launch --plan @opciones
~~~

Check the drive, the space, and the port. Use Ctrl + Shift + Esc → Performance to look at free memory. On NVIDIA you can also check the following.

~~~powershell
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv
Get-NetTCPConnection -LocalPort 18352 -State Listen -ErrorAction SilentlyContinue
~~~

If the last command finds a service, do not continue on that port.

## 3. Start and verify the model

~~~powershell
$env:LAB_KEY = [guid]::NewGuid().ToString("N")
.\bin\strata.cmd launch @opciones --api-key-env LAB_KEY --no-tui --yes
~~~

A second shell does not inherit your original session variables. For two windows, finish setup, stop only your manual test using the shutdown instructions below, run Arrancar-IA.bat under the same Windows account and wait for the model. In the new shell load its protected key as shown. Skip this block for a temporary key in the original shell.

~~~powershell
$file=Join-Path $env:LOCALAPPDATA 'InsidePCLab\Strata01.key'
$secure=Get-Content -LiteralPath $file | ConvertTo-SecureString
$env:LAB_KEY=[Net.NetworkCredential]::new('',$secure).Password
~~~

Check the catalog

~~~powershell
$cabecera = @{Authorization="Bearer $env:LAB_KEY"}
(Invoke-RestMethod http://127.0.0.1:18352/v1/models -Headers $cabecera).data
~~~

The installer needs Internet access to download the files. The meter query goes to the local address. Do not share the key or the full launcher output. In the recording the output is redacted and the weight preparation is separated from GPU usage so the workshop service stays available. Use the normal launcher from the example. Invoking setup.py by hand with the bundled Python without the launcher environment caused a pip error in the lab.

## 4. Time it

Install [Python 3.12 for Windows](https://www.python.org/downloads/windows/) with the py launcher. Go to the 01 folder of the repository and open PowerShell in the folder where you see medir.py. Use the key from the previous step in the hidden input. If you prefer not to copy it, in the same startup window go to that folder and run the variant with --clave-entorno.

~~~powershell
py -3.12 --version
py -3.12 medir.py
~~~

Clipboard-free alternative; only one of the two variants is needed.

~~~powershell
py -3.12 medir.py --clave-entorno
~~~

To read the latest CSV, go to the test folder.

~~~powershell
$f = Get-ChildItem medicion-*.csv | Sort-Object LastWriteTime -Descending | Select-Object -First 1
py -3.12 lectura.py $f.Name
~~~

The first measurement counts up to the first visible content. The total includes closing the stream. The rate divides the reported output tokens by the total time, including the wait. If the engine does not report the count, it is left blank. The check requires the full sequence from 1 to 30 separated by spaces. Also verify that fin is stop. The median includes all three runs, even if there are accuracy errors. Repeating the same text can favor caching. This short test does not measure performance with 32K filled. The 128K reference belongs to another workshop test, with 128,071 input tokens, three keys retrieved, and 79.36 s until the first visible response.

## 5. When you are done

Go back to the initial window and confirm before stopping that the status corresponds to your exercise. The stop command acts on the instance managed by that launcher.

~~~powershell
Set-Location "$raiz\Strata"
.\bin\strata.cmd launch --status
~~~

Only if it matches the test, run the following.

~~~powershell
.\bin\strata.cmd launch --stop
Remove-Item Env:LAB_KEY
Remove-Variable cabecera
~~~

Closing the engine frees resources. The weights remain on disk for the next startup.


### When preparing the model for the first time

The 30-second conversion estimate was too short in the workshop. The last layer reached 78 s, the input table reached 107 s, and the GGUF file of 1,021 tensors closed at 164 s. After that the expert package was prepared. These figures measure the initial preparation on this PC. The CSV starts measuring once the server is already available.


### If the plan works but startup rejects the local address

In the recorded version, --listen 127.0.0.1 passed the plan but failed at startup because the launcher looked for that address among the network adapters. Use --access local, as in the guide. Do not select LAN to resolve this error. The plan may indicate a smaller download if the weights are already on disk. At startup an MTP prediction layer of about 380 MB was also added.

## Results from the recording

| Run | First visible output | Total time | Output tokens / total time | Exact sequence |
|---|---:|---:|---:|---|
| 1 | 0.4362 s | 0.9639 s | 84.03 | Yes |
| 2 | 0.0449 s | 0.5819 s | 139.21 | Yes |
| 3 | 0.0414 s | 0.5438 s | 148.95 | Yes |

All three finished with stop. The model was already loaded and had responded to the Strata check. The meter requested zero temperature, no extended reasoning, and a limit of 256 output tokens. The server reported 81 tokens per response. The value of 139.21 is the median of the overall rate in this short example. It does not allow predicting the speed of a long programming session. The installation directory and the practice together took up about 34.7 decimal GB.

The terminal recording is driven by scripts that run the commands, show progress, and filter the output. Arguments are split across lines for readability. Copy the complete blocks from this guide. The capture of the initial plan illustrates the download before having the files, and the one of the corrected command shows the local access used when measuring.
