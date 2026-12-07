import { isTauri, invoke } from '@tauri-apps/api/core';
import { emulateIpcCall } from './mock';

/**
 * Invokes native Tauri IPC or executes local high-speed simulator.
 */

export async function callIpc<T>(cmd: string, args?: Record<string, unknown>): Promise<T> {
  if (isTauri()) {
    try {
      return await invoke<T>(cmd, args);
    } catch (err) {
      console.error(`[FastTeX IPC] Native invoke error for '${cmd}':`, err);
      throw err;
    }
  }

  // Fallback simulator for standalone Web preview & dev mode
  return emulateIpcCall<T>(cmd, args);
}
