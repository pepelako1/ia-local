[Español](README.md) · [English](README.en.md) · [AGENTS.md](AGENTS.md)

# Inside PC Lab / 07 · Tailscale + Open WebUI

Necesitas Windows, Python 3, móvil y permiso del administrador de tu red. Descarga y extrae este proyecto. Abre PowerShell en la carpeta que contiene demo.py.

## 1. Instalar Tailscale oficial en tu PC (Windows)

1. Abre en tu navegador la página oficial de descargas: **https://tailscale.com/download** (elige Windows). También está disponible en Microsoft Store; usa solo la web oficial o la Store, nunca instaladores de terceros.
2. Ejecuta el instalador. Windows pedirá **permiso de administrador** una sola vez, para instalar el servicio de Tailscale. Es normal y necesario.
3. Inicia sesión con **tu** cuenta (Google, Microsoft, GitHub…). No creas cuentas compartidas.
4. Comprueba que tu PC aparece en la lista de dispositivos de la bandeja del sistema (icono de Tailscale junto al reloj) o ejecuta:

```powershell
tailscale status
```

Deberías ver tu equipo con estado de conexión. Anota el **nombre de tu máquina** (por ejemplo `mi-pc`): lo usarás en la URL del paso 5.

> ℹ️ En Windows el servicio de Tailscale se instala como servicio del sistema, pero tú solo usas la CLI (`tailscale ...`) desde PowerShell sin necesidad de ser administrador para el día a día.

## 2. Instalar Tailscale en el móvil (oficial)

1. En el móvil, instala la app **oficial de Tailscale**:
   - iPhone: App Store → busca "Tailscale".
   - Android: Google Play → busca "Tailscale".
   - La web oficial de descargas también enlaza las apps móviles: https://tailscale.com/download
2. Abre la app e **inicia sesión con la misma cuenta** que usaste en el PC.
3. Activa el interruptor **Connect / Conectar**. En Android/iOS el sistema pedirá permiso de **VPN**; es el permiso que usa Tailscale para unir los dispositivos. Concede solo ese.
4. Comprueba que tu PC aparece en la lista de la app.

## 3. Revisar antes de compartir

En Access controls limita TCP 10443 al usuario y equipo previstos. Comprueba también las reglas amplias existentes. Si no puedes verificarlo, detente. Los certificados públicos pueden revelar el nombre del nodo. Evita nombres personales. No actives Funnel.

## 4. Laboratorio

```powershell
tailscale serve status
Get-NetTCPConnection -LocalPort 10443 -State Listen -ErrorAction SilentlyContinue
python demo.py
```

Si alguno muestra el puerto ocupado, no cambies nada. Comprueba http://127.0.0.1:19081. Abre otra consola y, solo si tienes autorización, ejecuta la siguiente orden. Si solicita habilitar HTTPS revisa la solicitud primero.

```powershell
tailscale serve --bg --https=10443 http://127.0.0.1:19081
tailscale serve status
```

## 5. Probar desde el móvil con datos móviles

1. En el móvil, **desactiva el Wi-Fi** (así fuerzas el uso de datos móviles: verificamos que Tailscale funciona sin depender de tu red local).
2. Abre la app de Tailscale y asegúrate de que está **Conectado**.
3. En el navegador del móvil abre: `https://<nombre-de-tu-pc>.<tu-tailnet>.ts.net:10443`
4. Deberías ver el mensaje de `demo.py`. 🎉

Si no carga: comprueba que Tailscale está conectado en ambos dispositivos, que `tailscale serve status` muestra la ruta, y que `demo.py` sigue en marcha en la PC.

Copia la URL real mostrada por Serve. Verifica que una identidad sin permisos queda fuera. Retira exclusivamente la ruta que has creado. Detén demo.py con Ctrl+C y compara con el estado inicial.

```powershell
tailscale serve --https=10443 off
tailscale serve status
```

## 6. Open WebUI

Con el administrador del bloque de Open WebUI ya creado, edita una copia de Abrir-WebUI.ps1. Sustituye sus opciones equivalentes antes de iniciar la interfaz. Usa el origen real sin barra final. Reinicia la copia y comprueba el inicio de sesión local.

```powershell
$env:WEBUI_AUTH = 'True'
$env:ENABLE_SIGNUP = 'False'
$env:ENABLE_INITIAL_ADMIN_SIGNUP = 'False'
$env:CORS_ALLOW_ORIGIN = 'http://127.0.0.1:18082;https://pc.tailnet.ts.net:10443'
```

Con el puerto ya libre y las mismas comprobaciones de permisos, usa ahora

```powershell
tailscale serve --bg --https=10443 http://127.0.0.1:18082
```

Abre una conversación desde datos. Si falla revisa primero la interfaz local, después el origen. Para revertir repite el paso 5 y vuelve al lanzador anterior. Probado con la página de ejemplo en el propio servidor, HTTPS y retirada con estado idéntico. En una prueba aparte, la SHIELD de casa recibió HTTP 200 para la página del taller. Falta validar un chat desde el teléfono con datos móviles.

[Tailscale Serve](https://tailscale.com/kb/1312/serve) · [Grants](https://tailscale.com/kb/1324/grants)
