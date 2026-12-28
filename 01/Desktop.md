# What you see on screen
An isolated Windows desktop and separate folders were used for filming. Use the paths in guides 01 and 02 for the BAT shortcuts. The course model listens on port 18352. Browse to http://127.0.0.1:18082. The workshop profile has 128K context, the course uses 32K.
## Model path
Use an absolute path for --data-dir. Copy the full block from 01-qwen-strata/Guia.en.md. Running the plan alone does not download the model.
## Agents
Check the current documentation for [Node](https://nodejs.org/en/download), [OpenClaw](https://docs.openclaw.ai/start/getting-started) and [OpenCode](https://opencode.ai/docs/). These steps reproduce the isolated test in a new folder. Review the packages first. The installation skips automatic scripts. Rebuilding OpenCode runs its installer. Review any warnings individually before approving scripts.

~~~powershell
node --version
npm.cmd --version
npm.cmd install --no-audit --no-fund --ignore-scripts openclaw@2026.12.11 opencode-ai@1.18.34
npm.cmd rebuild opencode-ai
.\node_modules\.bin\opencode.cmd --version
.\node_modules\.bin\openclaw.cmd --version
~~~
The version checks and provider listing succeeded. Some dependencies may need their own setup. Use the respective .cmd path in guide 06 for a local installation. Use an isolated profile for onboarding. We opened the wizard without changing the production profile. Listing a model does not prove inference. Check a real response and the model ID. Guide 06 explains the optional ACP path separately from the workshop bridge.
## Mobile
The mobile-sized demo is a browser viewport on a PC. A separate HTTPS check was made from a SHIELD at home. Actual cellular chat is still pending. Keep the model API private and retain authentication. Guide 07 covers private access and rollback.
