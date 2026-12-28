[OpenClaw from scratch · start here for the recorded test](Curso/README.en.md)

[Español](README.md) · **English**

# 06 · OpenClaw and OpenCode

Change the requirements of a coding task and run the tests for both versions.

One cable is left in the store. There are three more in the warehouse. To reach five you have to order **one**. We'll ask an agent to write the program, give it the second requirement in the same session, and examine its work from the outside.


## Opening the tools

1. Install [OpenCode](https://opencode.ai/docs/) and [OpenClaw](https://docs.openclaw.ai/start/getting-started) following their Windows setup guides. Check both versions. Reopen the terminal if a command is missing. WSL has its own environment and localhost.
2. Start the model with the episode 01 BAT. In that PowerShell window switch to the practice directory and type $env:STRATA_API_KEY=$env:LAB_KEY. Never print the key. Follow the provider setup below and match the compact model ID to your server.
3. Run **opencode** in that folder or **opencode web --hostname 127.0.0.1** in the browser. Follow the displayed URL. The port can change. If pairing is requested use the current private link. Verify the selected model.
4. In another terminal run **openclaw onboard** once. Choose your local OpenAI-compatible provider at http://127.0.0.1:18352/v1, the returned model ID and a local key via the installed secret management mechanism. Do not commit credentials. WebUI accounts do not configure OpenClaw.
5. Check **openclaw gateway status**. Start **openclaw gateway** in a dedicated terminal if needed. Run **openclaw dashboard** in another. The default port is 18789. Repeat dashboard if the link expires. Do not share that URL.
6. Request a read-only test. Review ACP below before delegation. The two apps do not connect simply by opening both. The workshop uses its own bridge. A clean ACP install has not been tested here.

[OpenClaw Dashboard](https://docs.openclaw.ai/cli/dashboard) · [OpenCode Web](https://opencode.ai/docs/cli/web/)

## Reproduce the result in two minutes

From this folder run the following commands with Python 3.12. On other systems replace py -3.12 with your local interpreter. Use only the fictitious tables from this exercise and new output names. These programs write CSV and never contact a store.

~~~powershell
py -3.12 v1/reponer.py tienda.csv resultado-tienda.csv
Get-Content resultado-tienda.csv
py -3.12 v1/reponer.py dos.csv resultado-invalido.csv
py -3.12 v2/reponer.py dos.csv resultado-global.csv
Get-Content resultado-global.csv
py -3.12 test_examen.py
~~~

The second command that runs version 1 **must fail** with a duplicate reference on row 6. Version 1 assumes one code per row and only supports one location. Do not pass it the same input and output file. Version 2 groups stock before calculating what is missing and rejects the same path as both input and output. Do not use aliases or links to the same file. Treat the output as text data, especially if a spreadsheet might strip leading zeros from the codes.

| Reference | Store | Warehouse | Global minimum | Initial order | Final order |
|---|---:|---:|---:|---:|---:|
| 0012 | 1 | 3 | 5 | 4 | 1 |
| 0031 | 3 | 0 | 3 | 0 | 0 |
| 0042 | 8 | 0 | 2 | 0 | 0 |
| 0050 | 0 | 0 | 2 | 2 | 2 |

Items with a zero order are omitted. The output for dos.csv looks like this.

~~~text
referencia;pedir
0012;1
0050;2
~~~

To review the tests created by the agent they are run separately, because both directories contain modules with the same name.

~~~powershell
py -3.12 v1/run_tests.py
py -3.12 v2/run_tests.py
~~~

Twelve tests from the first version, 15 from the second and six independent cases in [test_examen.py](test_examen.py) were checked. The exam uses temporary directories. It also verifies that a discrepancy between the minimums neither creates nor alters the output and that version 2 does not overwrite its own input.

## How the assignment was recorded

We used the workshop tool from a terminal. It calls OpenClaw's private bridge, which delegates to OpenCode V2. The recording shows status summaries and commands on real files. No conversation in the web interface was recorded. We used Qwen4 served by Strata with context configured at 131,072 tokens. That capacity does not indicate how many tokens the task consumed.

1. We opened a new folder with a programming profile and the contents of [pide.txt](pide.txt). We authorized one-time execution of the test script after reviewing it.
2. We kept the initial version in v1. The first rejection of the second warehouse respects the original contract.
3. We sent [cambio.txt](cambio.txt) to the same assignment. Qwen tested the new requirements before completing the fix. We reviewed the execution permissions for the tests and checked the closing of the second turn.
4. We compared the full identifiers of both OpenCode sessions and they matched. Only a fragment is shown on screen. The v2 files match the agent's delivery. The independent exam was written outside its folder.

The workshop bridge is private. The downloadable files allow you to repeat the exam separately. The following sections describe another way to connect the tools from their original projects. ACP was not enabled in our workshop for this recording.

## Prepare your own environment

### 1. Check Strata

Follow the [chapter 01 installation](../01-qwen-strata/Guia.en.md) and check the real identifier. The example uses 18352. The server in the recording used 18342 to query the model and a local coordinator for inference. Adapt the port to your instance.

~~~powershell
$base = 'http://127.0.0.1:18352/v1'
if ($env:LAB_KEY) { $env:STRATA_API_KEY = $env:LAB_KEY }
$headers = @{}
if ($env:STRATA_API_KEY) { $headers.Authorization = "Bearer $env:STRATA_API_KEY" }
(Invoke-RestMethod "$base/models" -Headers $headers).data | Select-Object id,context_length
~~~

If you need a key, put it in the environment of the process that will run OpenCode, never in the repository. A service already started does not inherit variables from a new terminal. If you get a 401, verify the environment before retrying. Also check that both agents use local providers. The OpenCode configuration does not change OpenClaw's main model.

### 2. Try OpenCode first

Install [OpenCode](https://opencode.ai/docs/) following the instructions for your system. Open another empty folder so you don't modify these examples. Review [opencode.ejemplo.json](opencode.ejemplo.json) and copy the file there as opencode.json. If there is already a configuration, keep the original one. Adapt baseURL, the models key and the model field to your server's identifier. The template uses an OpenAI-compatible provider and requests permission for the tools. It does not by itself constitute system isolation.

~~~powershell
opencode --version
opencode models taller
opencode
~~~

Verify the selected model. To test OpenCode only, paste the first task, review the files and enter the change in the same conversation. To test delegation, use a new folder with the same provider and follow the section below. Installing tools and dependencies may require Internet access.

### 3. Documented alternative with OpenClaw and ACP

Install [OpenClaw](https://docs.openclaw.ai/start/getting-started), configure your local provider, and verify the agent in a private chat. First check whether you already have the connector. Only if you are missing it and you are responsible for that installation, follow the [acpx guide](https://docs.openclaw.ai/tools/acp-agents/quickstart).

~~~powershell
openclaw --version
openclaw plugins list
openclaw plugins install @openclaw/acpx
openclaw config set plugins.entries.acpx.enabled true
~~~

Apply the reload steps indicated for your version. If there is a list of allowed add-ons, it must support acpx. Keep the access restrictions. The OpenClaw process must be able to find OpenCode, its project configuration, and its local key. Use a lab environment with limited permissions. If the channel does not allow approving an action, go back to the interactive terminal and review it there.

In the private chat, check the connector, open the session, and query the status. Run the commands one at a time. Stop if the diagnostic fails or if the directory, model, or account does not match.

~~~text
/acp doctor
/acp spawn opencode
/acp status
~~~

Once the session is linked to the conversation, paste the contents of pide.txt. Wait for the result and keep a copy of the files. Send cambio.txt in that same session, without another spawn. If it is not linked, check your channel's support in the ACP guide before sending the request. Compare IDs from the same system; do not compare the chat identifier with OpenCode's internal identifier.

## Challenge

The provider only sells boxes of five. If one unit is missing, buy a box and four are left over. If six are missing, buy two and four are left over. If nothing is missing, do not buy anything. Write out those cases before requesting the third version.

## Original sources

- [OpenClaw](https://github.com/openclaw/openclaw) and [ACP sessions](https://docs.openclaw.ai/tools/acp-agents)
- [OpenCode](https://github.com/anomalyco/opencode), [providers](https://opencode.ai/docs/providers/), [permissions](https://opencode.ai/docs/permissions/) and [ACP protocol](https://opencode.ai/docs/acp/)
- [Strata](https://github.com/Niko1221/Strata) and [Qwen4](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Python CSV module](https://docs.python.org/es/3/library/csv.html)

[Index](../README.en.md)

[Agent instructions](AGENTS.md) · [Prompt to copy](PEDIR-A-TU-IA.txt)

