# Store submission package

**Upload this file for store updates** (Chrome already live; Edge Partner Center as needed):

```text
dist/STORE_SUBMIT_THIS.zip
```

Chrome listing: https://chromewebstore.google.com/detail/fagmaakdcdjlkmpejbdmpadjobcancij

Same bytes, versioned name:

```text
dist/ScenarioReplayChart-Launcher-0.1.0-chrome-web-store.zip
```

Zip layout (required by Chrome): `manifest.json` is at the **root** of the archive (not inside an `extension/` folder).

Rebuild after changing `extension/`:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\pack_extension_store.ps1
```

Local “Load unpacked” still uses the `extension/` folder, not this zip.
