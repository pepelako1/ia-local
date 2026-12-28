# OpenClaw from scratch on Windows

[Español](README.md) · [Back](../README.en.md)

Use a fresh course folder under a standard Windows account. This test asks Qwen in Strata to read a fictional inventory through OpenClaw. It limits the agent to workspace reads. Tool restrictions do not replace OS isolation. No gateway, remote access or OpenCode delegation is needed.

## Install

Start the [course model](../../01-qwen-strata/Guia.en.md) with Arrancar-IA.bat and leave it running. Open a second PowerShell in Curso under the same Windows account. Review each script first. Install [Node 24 with npm](https://nodejs.org/en/download) and [Python 3](https://www.python.org/downloads/windows/). [OpenClaw source](https://github.com/openclaw/openclaw).

~~~powershell
node --version
npm.cmd --version
python --version
npm.cmd install --prefix . --save-exact --prefer-offline --ignore-scripts --no-audit --no-fund openclaw@2026.9.6
.\node_modules\.bin\openclaw.cmd --version
~~~

This version is pinned for the isolated lab only. On the recording PC 2026.12.11 passed configuration validation but encountered Windows error 4395 while locking the profile. Do not remove locks or stop shared services.

## Connect and verify

~~~powershell
. .\Sesion.ps1
& $claw config validate
Get-Content .\lab\stock.csv
Get-Content .\reto.txt
python prueba.py
~~~

Keep both dots and the space between them. If script execution is restricted, consult your administrator. The session script opens the BAT key for your Windows account. On first run perfil.py queries /models and generates ai-home/openclaw.json with a LAB_KEY reference. Never share credentials, logs or your working directory.

The course uses http://127.0.0.1:18352/v1 with 32K. The recorded agent test used our workshop coordinator on 18087/qwen/v1 at 128K. Keep the course settings if using the BAT. Check the URL, context and credentials if using another server. Running python perfil.py directly replaces the practice JSON.

Item 0012 has one unit in the shop, three in storage and a target of five. Look for LAB-0012-1, your Qwen ID and PRUEBA SUPERADA. The test checks both text and model ID. Check the CSV, the model and the service if this fails. To ask another question, run the following in the same shell.

~~~powershell
& $claw agent --local --agent main --message "Read stock.csv and explain the calculation"
~~~

Next time, start the BAT and repeat the connection steps. The Open WebUI account is separate.
