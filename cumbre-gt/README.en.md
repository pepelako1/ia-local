# Cumbre GT · A racing game built with local AI

[Watch the tutorial in Spanish](https://youtu.be/3FwtnIog8AU) · [Short](https://youtube.com/shorts/DKUNstI_6d0)

[Download the game and sources](https://raw.githubusercontent.com/pepelako1/ia-local/main/cumbre-gt/Cumbre-GT.zip) · [Español](README.md)

Extract the complete archive. Open CumbreGT/WebGL/index.html in Chrome with WebGL 2 enabled. Select Conducir. Use W to accelerate, A and D to steer, S or space to brake, R to reset and Escape to leave the race. Can you reach all three gates in under 30 seconds?

Back up pista.js. Change PINTURA from #e52906 to #00baff in the original file, save and reload. Run `node test.cjs` from WebGL. The third simulation finishes in 20.702 seconds with two collisions.

The Unreal project requires Unreal 5.9 on Windows, Visual Studio C++ game tools, Windows SDK and the editor Python plugin. Run `python Scripts/verifica.py` from Unreal to validate the mesh. Review Construir.cmd, run it to build the module and generate materials, then open Cumbre.uproject and press Play. A clean-machine build of this package is still unverified.

Qwen helped generate vegetation and Codex integrated and tested the web controls. The video uses simulated keys in Chrome and an automatic camera in Unreal. The two versions have different rules. Three.js is bundled with its license. Unreal Engine is a separate install.
