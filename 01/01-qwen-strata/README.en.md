[Español](README.md) · **English**

# 01 · Qwen4 on Windows with Strata

Time the first token and compare three responses.

[Step-by-step guide](Guia.en.md)

How long do you wait until you see the first word?

## Start again with a double-click

First complete [setup and the initial test](Guia.en.md). Download the project ZIP, extract it and double-click [Arrancar-IA.bat](Arrancar-IA.bat). You can create a desktop shortcut. The default installation is C:\IA\Curso-Strata\Strata with weights in the course's Datos folder. Edit RAIZ in the BAT if you changed the location.

This starts compact Qwen4 with a 32K context, text only and one parallel slot on local port 18352. Keep the window open. If the port is busy, check the existing process. Open WebUI starts separately as shown in the Open WebUI section.

On first use the launcher creates a key, different from the temporary setup key. Windows encrypts it for the current user in %LOCALAPPDATA%\InsidePCLab\Strata01.key. To repeat the benchmark, change back to the project folder in that same window and use --clave-entorno. For the Open WebUI section, follow the LAB_KEY instructions from that window. Never post keys or console screenshots.

The --check option only checks paths and displays the version. Follow the guide to stop your own instance. Avoid profiles already running a shared Strata service.

## Starting point

Windows x64, PowerShell, and Python 3.12. Read Guia.en.md before downloading.

## Demonstration

1. Verify the ZIP with SHA-256 and run the Strata plan. Use local access.
2. Show the model and the context. Measure three identical responses and keep the CSV.
3. Compare the first turn with the median. Separate the cold start from the query with the model already warmed up.

## Evidence and limits

Recording. Three successes. The first text took 0.4362 s on the first turn. The overall median was 0.5819 s.

### Local practice

Run from this folder with Python 3.12.

~~~console
python lectura.py ejemplo.csv
~~~


## Original sources

- [Strata 0.2.41](https://github.com/Niko1221/Strata/releases/tag/v0.2.41)
- [Original Qwen4](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Strata adaptation](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)

[Back to index](../README.en.md)

[Agent instructions](AGENTS.md) · [Prompt to copy](PEDIR-A-TU-IA.txt)
