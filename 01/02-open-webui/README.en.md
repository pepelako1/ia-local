[Español](README.md) · **English**

# 02 · Open WebUI without Docker

Open the chat and check which local model responds.

A browser-based interface on Windows, with history and files, no Docker. We install Open WebUI from scratch in a new folder. We start from [Qwen4 running on Strata](../01-qwen-strata/Guia.en.md), Python 3.12 and uv. The example uses fictional data.

## 1. First setup only

Complete episode 01 first. Use Windows x64, Python 3.12 and uv. Extract the episode ZIP. If the course environment already exists at C:\IA\Curso-WebUI, skip to step 2. Otherwise open PowerShell and check py -3.12 --version and uv --version. Initial downloads require internet. See [Python](https://www.python.org/downloads/windows/) and [uv](https://docs.astral.sh/uv/getting-started/installation/).

~~~powershell
$dir = 'C:\IA\Curso-WebUI'
if (Test-Path -LiteralPath $dir) { throw 'Elige una carpeta nueva' }
New-Item -ItemType Directory -Path $dir
Set-Location -LiteralPath $dir
uv venv --python 3.12 .venv
.\.venv\Scripts\python.exe --version
uv pip install --python .venv\Scripts\python.exe open-webui==0.14.3
.\.venv\Scripts\python.exe -c "from importlib.metadata import version;print(version('open-webui'))"
~~~

## 2. Daily launch

1. Double-click Arrancar-IA.bat from episode 01. Leave its window open.
2. Keep [Abrir-WebUI.bat](Abrir-WebUI.bat) beside [Abrir-WebUI.ps1](Abrir-WebUI.ps1) in the extracted folder. Double-click the BAT. You can create a desktop shortcut. Do not disable execution policy if Windows blocks a downloaded script.
3. On this same PC visit [http://127.0.0.1:18082](http://127.0.0.1:18082) if the browser does not open. Strata uses 18352 for its API. The workshop port 18342 shown in the manual demo does not apply to these launchers.
4. Click **Get started** once to create your local administrator account. Use a unique password. Sign in with that account on later visits. Windows protects the separate Strata key for your Windows profile and the launcher reads it automatically.
5. Check Qwen4 is selected. Ask how many cables to buy to reach eight when the shop has three and the warehouse two. Our test returned three.

## 3. Troubleshooting

- Busy port. Check the existing page and identify the listener. Never stop unrelated services.
- 401 or missing model. Use both BAT files under the same Windows account. Wait for startup and check the profile and port. Keep your database and key intact.
- The first launch may take over a minute. The launcher waits up to five minutes for Qwen. Check both windows.
- Use this dedicated course environment. ENABLE_PERSISTENT_CONFIG=False gives launcher settings priority for this process. Access requires login and is local to this computer. Stop WebUI with Ctrl+C and follow episode 01 to shut down Strata.

## 4. Test history and an attachment

- Send "For this chat, my project is called FARO. Reply with only the project name." Reload the browser and ask "What is the project called? Answer in one word." In the workshop FARO was returned in both turns.
- Open a new chat. Click + and Upload Files. Select [pedidos.txt](pedidos.txt). Wait until you see the attachment. Use this question from the recording or the [variant prepared by Qwen](pregunta.txt).

> Excluding voided ones, calculate the exact total amount and the pending orders. A single line in the format TOTAL=0,00€ PENDIENTES=0

To verify it, go back to the 02-webui folder in another terminal and run the offline checker.

~~~powershell
py -3.12 verificar.py
py -3.12 test_verificar.py
~~~

| Observed result | Value |
|---|---|
| Model | qwen4-35b-a3b-ud-iq3_xxs |
| Configured context | 131,072 tokens |
| Voided | PED-0100, excluded from the total |
| Calculation | 12.50 + 34.95 + 23.05 + 18.75 = €89.25 |
| Pending | PED-0007, PED-0042 and PED-0250 |
| Single-line format | Qwen added a breakdown below |

No commercial transaction was sent. The total includes the shipped order and the three pending ones. The program checks validate the sample table and the Python result. The chat response was cross-checked on screen separately.

## Original sources

- [Open WebUI · official installation](https://docs.openwebui.com/getting-started/quick-start/) and [repository](https://github.com/open-webui/open-webui)
- [Open WebUI on PyPI](https://pypi.org/project/open-webui/) and [project environment variables](https://github.com/open-webui/open-webui/blob/main/backend/open_webui/env.py)
- [uv · Python environments](https://docs.astral.sh/uv/pip/environments/)
- [Strata](https://github.com/Niko1221/Strata) and [Qwen](https://github.com/QwenLM)
- [Python · decimal](https://docs.python.org/es/3/library/decimal.html)

[Back to the index](../README.en.md)

[Agent instructions](AGENTS.md) · [Prompt to copy](PEDIR-A-TU-IA.txt)
