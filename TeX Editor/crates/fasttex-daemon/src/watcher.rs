//! File watcher for automatic live re-compilation on source edits.

use notify::{Config, Event, EventKind, RecommendedWatcher, RecursiveMode, Watcher};
use std::path::{Path, PathBuf};
use std::sync::mpsc::channel;
use std::time::Duration;
use tokio::sync::mpsc as tokio_mpsc;
use tracing::{debug, error, info};

use crate::error::DaemonError;
use crate::runner::{CompileOptions, CompileResult, TeXLiveRunner};

/// Watches LaTeX files and triggers live recompilation.
pub struct LiveWatcher {
    runner: TeXLiveRunner,
    source_file: PathBuf,
    options: CompileOptions,
}

impl LiveWatcher {
    pub fn new(runner: TeXLiveRunner, source_file: impl AsRef<Path>, options: CompileOptions) -> Self {
        Self {
            runner,
            source_file: source_file.as_ref().to_path_buf(),
            options,
        }
    }

    /// Spawns a background watch loop that delivers `CompileResult` on each modification.
    pub async fn run_watch_loop(
        self,
        tx: tokio_mpsc::Sender<CompileResult>,
    ) -> Result<(), DaemonError> {
        let (sync_tx, sync_rx) = channel();

        let mut watcher = RecommendedWatcher::new(sync_tx, Config::default())
            .map_err(|e| DaemonError::Internal(format!("Watcher init error: {}", e)))?;

        let watch_path = self
            .source_file
            .parent()
            .unwrap_or_else(|| Path::new("."));

        watcher
            .watch(watch_path, RecursiveMode::NonRecursive)
            .map_err(|e| DaemonError::Internal(format!("Watch register error: {}", e)))?;

        info!(
            "Watching for LaTeX file changes in {} (Target: {})...",
            watch_path.display(),
            self.source_file.display()
        );

        // Perform initial compilation
        if let Ok(res) = self.runner.compile(&self.source_file, &self.options).await {
            let _ = tx.send(res).await;
        }

        loop {
            // Check for file system events with debounce
            let mut got_event = false;
            while let Ok(event_res) = sync_rx.try_recv() {
                match event_res {
                    Ok(event) => {
                        if is_relevant_event(&event, &self.source_file) {
                            got_event = true;
                        }
                    }
                    Err(e) => {
                        error!("File watch notification error: {}", e);
                    }
                }
            }

            if got_event {
                // Short debounce to let editors finish flush
                tokio::time::sleep(Duration::from_millis(50)).await;

                // Drain any additional events during debounce
                while sync_rx.try_recv().is_ok() {}

                debug!("Triggering incremental compilation for change...");
                match self.runner.compile(&self.source_file, &self.options).await {
                    Ok(res) => {
                        if tx.send(res).await.is_err() {
                            break; // Receiver dropped
                        }
                    }
                    Err(e) => {
                        error!("Incremental compilation error: {}", e);
                    }
                }
            }

            tokio::time::sleep(Duration::from_millis(40)).await;
        }

        Ok(())
    }
}

fn is_relevant_event(event: &Event, target_file: &Path) -> bool {
    matches!(
        event.kind,
        EventKind::Modify(_) | EventKind::Create(_)
    ) && event.paths.iter().any(|p| {
        p == target_file || p.extension().and_then(|s| s.to_str()) == Some("tex")
    })
}
