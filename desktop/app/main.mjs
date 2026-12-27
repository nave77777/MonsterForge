// MonsterForge desktop app: runs the MonsterForge server in-process on
// 127.0.0.1 and shows the web UI in a window. User data (accounts, projects,
// settings) lives in %APPDATA%\MonsterForge\data; the parts library ships
// read-only with the app.
import { app, BrowserWindow, dialog, session, shell } from 'electron';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(here, '..', '..');

// MonsterForge works offline. Turn off Chromium's own background traffic too.
app.commandLine.appendSwitch('disable-background-networking');
app.commandLine.appendSwitch('disable-component-update');

if (!app.requestSingleInstanceLock()) {
  app.quit();
} else {
  let win = null;
  let server = null;

  app.on('second-instance', () => {
    if (win) {
      if (win.isMinimized()) win.restore();
      win.focus();
    }
  });

  // Plain-text log in %APPDATA%\MonsterForge\logs\main.log for troubleshooting.
  const logFile = path.join(app.getPath('userData'), 'logs', 'main.log');
  fs.mkdirSync(path.dirname(logFile), { recursive: true });
  const log = (line) => fs.appendFileSync(logFile, `${new Date().toISOString()} ${line}\n`);
  for (const level of ['log', 'warn', 'error']) {
    const orig = console[level].bind(console);
    console[level] = (...args) => {
      orig(...args);
      try { log(`[${level}] ${args.map(String).join(' ')}`); } catch { /* ignore */ }
    };
  }
  log(`starting ${app.getVersion()} packaged=${app.isPackaged}`);

  const resources = app.isPackaged ? process.resourcesPath : null;
  process.env.STORAGE_DIR = path.join(app.getPath('userData'), 'data');
  process.env.ASSETS_DIR = resources ? path.join(resources, 'assets') : path.join(repoRoot, 'storage', 'assets');
  process.env.LEGAL_DRAFTS_DIR = path.join(here, 'legal-drafts');
  process.env.MF_EDITION = 'desktop';
  process.env.WEB_DIST = resources ? path.join(resources, 'web') : path.join(repoRoot, 'apps', 'web', 'dist');

  async function createWindow() {
    const { startDesktopServer } = await import(pathToFileURL(path.join(here, 'server.mjs')).href);
    // Fixed preferred ports keep the same origin between launches (cookie choice, sign-in).
    server = await startDesktopServer([47821, 47822, 47823]);
    const origin = new URL(server.url).origin;

    // The window may only talk to the local server: every other request is blocked.
    session.defaultSession.webRequest.onBeforeRequest((details, done) => {
      const ok = details.url.startsWith(`${origin}/`) || /^(blob|data|devtools):/.test(details.url);
      if (!ok) log(`blocked request to ${new URL(details.url).host}`);
      done({ cancel: !ok });
    });
    session.defaultSession.setPermissionRequestHandler((_wc, permission, done) => done(permission === 'fullscreen'));
    session.defaultSession.setPermissionCheckHandler((_wc, permission) => permission === 'fullscreen');

    win = new BrowserWindow({
      width: 1440,
      height: 900,
      minWidth: 960,
      minHeight: 640,
      backgroundColor: '#111214',
      title: 'MonsterForge',
      autoHideMenuBar: true,
      show: false,
      webPreferences: { contextIsolation: true, sandbox: true, nodeIntegration: false, spellcheck: false, webviewTag: false, devTools: !app.isPackaged },
    });
    win.once('ready-to-show', () => win.show());

    // Anything outside the local app opens in the user's normal browser.
    win.webContents.setWindowOpenHandler(({ url }) => {
      if (url.startsWith('https:')) shell.openExternal(url);
      return { action: 'deny' };
    });
    win.webContents.on('will-navigate', (e, url) => {
      if (new URL(url).origin !== origin) {
        e.preventDefault();
        if (url.startsWith('https:')) shell.openExternal(url);
      }
    });

    win.webContents.on('will-attach-webview', (e) => e.preventDefault());

    await win.loadURL(server.url);
  }

  app.whenReady().then(() =>
    createWindow().catch((err) => {
      log(`startup failed: ${err?.stack ?? err}`);
      dialog.showErrorBox('MonsterForge could not start', String(err?.stack ?? err));
      app.quit();
    }),
  );

  app.on('window-all-closed', async () => {
    // Finish saving, but never linger in the background: that would block the next launch.
    if (server) await Promise.race([server.close().catch((err) => log(`closing: ${err}`)), new Promise((r) => setTimeout(r, 8000))]);
    app.quit();
  });
}
