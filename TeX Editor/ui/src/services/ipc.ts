import { ipcCommands } from './ipc/commands';
import { findActiveBlock, parseOutline } from './ipc/latexAnalysis';

export const IpcService = {
  ...ipcCommands,
  parseOutline,
  findActiveBlock,
};
