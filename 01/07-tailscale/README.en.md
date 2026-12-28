[Español](README.md) · [English](README.en.md) · [AGENTS.md](AGENTS.md)

# Inside PC Lab / 07 · Tailscale + Open WebUI

You need Windows, Python 3, a phone and authorization from your network administrator. Extract this project. Open PowerShell in the folder containing demo.py.

## 1. Install official Tailscale on your PC (Windows)

1. Open the official downloads page in your browser: **https://tailscale.com/download** (choose Windows). It is also available in the Microsoft Store; use only the official site or the Store, never third-party installers.
2. Run the installer. Windows will ask for **administrator permission** once, to install the Tailscale service. That is normal and required.
3. Sign in with **your own** account (Google, Microsoft, GitHub…). Do not create shared accounts.
4. Check that your PC appears in the system tray device list (Tailscale icon next to the clock), or run:

```powershell
tailscale status
```

You should see your machine with its connection state. Note your **machine name** (for example `my-pc`): you will use it in the URL in step 5.

> ℹ️ On Windows the Tailscale service is installed as a system service, but day to day you only use the CLI (`tailscale ...`) from PowerShell without needing to be an administrator.

## 2. Install Tailscale on your phone (official)

1. On your phone, install the **official Tailscale app**:
   - iPhone: App Store → search "Tailscale".
   - Android: Google Play → search "Tailscale".
   - The official downloads page also links the mobile apps: https://tailscale.com/download
2. Open the app and **sign in with the same account** you used on the PC.
3. Toggle **Connect**. On Android/iOS the system will ask for a **VPN** permission; that is the permission Tailscale uses to join the devices. Grant only that one.
4. Check that your PC appears in the app's device list.

## 3. Check before sharing

In Access controls restrict TCP 10443 to the intended identity and machine. Check existing broad rules too. Stop if uncertain. Public certificates can disclose the machine name. Avoid personal names. Keep Funnel off.

## 4. Lab

```powershell
tailscale serve status
Get-NetTCPConnection -LocalPort 10443 -State Listen -ErrorAction SilentlyContinue
python demo.py
```

If either check shows the port in use, leave it alone. Check http://127.0.0.1:19081. In a second terminal and only with permission, run the command below. Review any HTTPS enablement prompt first.

```powershell
tailscale serve --bg --https=10443 http://127.0.0.1:19081
tailscale serve status
```

## 5. Test from your phone with mobile data

1. On the phone, **turn off Wi-Fi** (this forces mobile data use: we verify Tailscale works without depending on your local network).
2. Open the Tailscale app and make sure it is **Connected**.
3. In the phone's browser open: `https://<your-pc-name>.<your-tailnet>.ts.net:10443`
4. You should see the `demo.py` message. 🎉

If it doesn't load: check that Tailscale is connected on both devices, that `tailscale serve status` shows the route, and that `demo.py` is still running on the PC.

Copy the actual URL returned by Serve. Test denial for an unauthorized identity. Remove only your own route. Stop demo.py with Ctrl+C and compare against your initial state.

```powershell
tailscale serve --https=10443 off
tailscale serve status
```

## 6. Open WebUI

Create the admin in the Open WebUI section first. Edit a copy of Abrir-WebUI.ps1 and replace matching settings before startup. Use the actual origin without a trailing slash. Restart and verify local sign-in.

```powershell
$env:WEBUI_AUTH = 'True'
$env:ENABLE_SIGNUP = 'False'
$env:ENABLE_INITIAL_ADMIN_SIGNUP = 'False'
$env:CORS_ALLOW_ORIGIN = 'http://127.0.0.1:18082;https://pc.tailnet.ts.net:10443'
```

After repeating the port and authorization checks, run

```powershell
tailscale serve --bg --https=10443 http://127.0.0.1:18082
```

Start a chat over mobile data. If it fails, check the local UI and then the origin. To roll back repeat step 5 and restore the old launcher. Tested the sample page from the host over HTTPS and verified identical Serve state after removal. An offsite SHIELD received HTTP 200 for the workshop test page. A live mobile chat over cellular is still pending.

[Tailscale Serve](https://tailscale.com/kb/1312/serve) · [Grants](https://tailscale.com/kb/1324/grants)
