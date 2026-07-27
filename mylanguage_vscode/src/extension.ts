import * as fs from "fs";
import * as path from "path";
import { ExtensionContext, window, workspace } from "vscode";
import {
  LanguageClient,
  LanguageClientOptions,
  ServerOptions,
  TransportKind,
} from "vscode-languageclient/node";

let client: LanguageClient | undefined;

const log = window.createOutputChannel("MyLanguage");

function hasMarker(dir: string): boolean {
  return fs.existsSync(path.join(dir, "mylanguage_python", "lsp", "server.py"));
}

function findRepoRoot(): string | undefined {
  // Don't just trust workspaceFolders[0] -- in a multi-root workspace, or
  // when the open folder is a subfolder of the monorepo (e.g. the Dev Host
  // opened mylanguage_python/samples), the folder that's open isn't
  // necessarily the repo root itself. Walk upward from every open folder
  // looking for the mylanguage_python/lsp/server.py marker.
  const folders = workspace.workspaceFolders ?? [];
  log.appendLine(`workspaceFolders: ${folders.map((f) => f.uri.fsPath).join(", ") || "(none)"}`);
  for (const folder of folders) {
    let dir = folder.uri.fsPath;
    for (;;) {
      if (hasMarker(dir)) {
        return dir;
      }
      const parent = path.dirname(dir);
      if (parent === dir) {
        break; // reached filesystem root
      }
      dir = parent;
    }
  }
  return folders[0]?.uri.fsPath;
}

export function activate(context: ExtensionContext): void {
  log.appendLine("activate() called");
  context.subscriptions.push(log);

  const root = findRepoRoot();
  log.appendLine(`resolved root: ${root ?? "(none)"}`);
  if (!root) {
    log.appendLine("no workspace folder open -- nothing to do");
    return;
  }

  const config = workspace.getConfiguration("mylanguage");
  const pythonPath =
    config.get<string>("pythonPath") ||
    path.join(root, ".venv", "Scripts", "python.exe");
  const serverScript =
    config.get<string>("serverScript") ||
    path.join(root, "mylanguage_python", "lsp", "server.py");

  log.appendLine(`pythonPath: ${pythonPath} (exists: ${fs.existsSync(pythonPath)})`);
  log.appendLine(`serverScript: ${serverScript} (exists: ${fs.existsSync(serverScript)})`);

  if (!fs.existsSync(pythonPath)) {
    window.showWarningMessage(
      `MyLanguage: Python interpreter not found at ${pythonPath}. ` +
        `Set "mylanguage.pythonPath" in settings if your venv lives elsewhere.`
    );
    return;
  }
  if (!fs.existsSync(serverScript)) {
    window.showWarningMessage(
      `MyLanguage: language server script not found at ${serverScript}. ` +
        `Set "mylanguage.serverScript" in settings if it's been moved.`
    );
    return;
  }

  const serverOptions: ServerOptions = {
    command: pythonPath,
    args: [serverScript],
    transport: TransportKind.stdio,
  };

  const clientOptions: LanguageClientOptions = {
    documentSelector: [{ scheme: "file", language: "myl" }],
  };

  log.appendLine("constructing LanguageClient and starting it...");
  client = new LanguageClient(
    "mylanguageLsp",
    "MyLanguage Language Server",
    serverOptions,
    clientOptions
  );

  context.subscriptions.push({ dispose: () => client?.stop() });
  client
    .start()
    .then(() => log.appendLine("LanguageClient started successfully"))
    .catch((err) => {
      log.appendLine(`LanguageClient failed to start: ${err}`);
      window.showErrorMessage(`MyLanguage language server failed to start: ${err}`);
    });
}

export function deactivate(): Thenable<void> | undefined {
  return client?.stop();
}
