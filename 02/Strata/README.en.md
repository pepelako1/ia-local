# Run the Glimmer challenge on Windows

[Español](README.md)

Remove duplicates from [3, 1, 3, 2, 1] while preserving the first occurrence of each number. The expected output is [3, 1, 2]. The script checks the exact JSON list and accepts whitespace. Sorting the input fails this test.

## Run it yourself

If Glimmer is already running locally, skip to step 3.

1. Download the Windows x86_64 terminal from [Strata releases](https://github.com/Niko1221/Strata/releases). Extract it into an empty folder. Open PowerShell in the folder containing bin. Check the version and start the launcher.

~~~powershell
.\bin\strata.cmd --version
.\bin\strata.cmd launch
~~~

2. In the recorded example we used Strata 0.2.41 and Muse Glimmer 1.5 30B GSQ-RCO-IQ3_XXS. Start with 8K context, no pictures, one request at a time, local access only. Check available memory and disk space before downloading. Keep the server running.
3. Review [the script](Probar-Glimmer.ps1). Open PowerShell in the folder containing the script and replace 8080 with your actual local port. The video used 8081 because 8080 was busy.

~~~powershell
.\Probar-Glimmer.ps1 -Puerto 8080
~~~

The script expects exactly one model ID containing Glimmer at the local endpoint. The script's messages are in Spanish. To check the validator offline, run [Prueba-Aislada.ps1](Prueba-Aislada.ps1) from the same directory in a separate PowerShell session. It uses simulated responses. Follow your system's script execution policy.

## Ask a local assistant

Give your assistant this folder's link, or attach the README and script if it cannot browse.

> Read the guide and inspect the script. Check my existing setup and local Strata port. If Glimmer is running, reproduce the challenge without changing settings. Show the model ID, actual response and whether it preserved order. Ask before installing or modifying anything.
