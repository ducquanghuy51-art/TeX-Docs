//! Spawning TeX engines with a bounded run time.

use std::process::{Output, Stdio};
use std::time::Duration;
use tokio::process::Command;

use crate::engine::TeXEngine;
use crate::error::DaemonError;

/// Upper bound for one engine pass or format dump. A looping document (`\def\a{\a}\a`)
/// never exits on its own and would otherwise hold the compile lock forever.
pub const PASS_TIMEOUT: Duration = Duration::from_secs(180);

/// Runs a TeX command to completion, killing the process if it exceeds `timeout`.
pub async fn run_tex(mut cmd: Command, engine: TeXEngine, timeout: Duration) -> Result<Output, DaemonError> {
    cmd.stdin(Stdio::null())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        // TeX wraps log lines at 79 characters, splitting `C:/long/path/file.tex:12:` error markers.
        .env("max_print_line", "10000")
        .kill_on_drop(true);
    let child = cmd.spawn()?;
    match tokio::time::timeout(timeout, child.wait_with_output()).await {
        Ok(output) => Ok(output?),
        Err(_) => Err(DaemonError::Timeout { engine, secs: timeout.as_secs() }),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[tokio::test]
    async fn kills_a_process_that_runs_too_long() {
        let mut cmd = if cfg!(windows) {
            let mut c = Command::new("powershell");
            c.args(["-NoProfile", "-Command", "Start-Sleep -Seconds 30"]);
            c
        } else {
            let mut c = Command::new("sleep");
            c.arg("30");
            c
        };
        cmd.current_dir(std::env::temp_dir());
        let started = std::time::Instant::now();
        let err = run_tex(cmd, TeXEngine::PdfLatex, Duration::from_millis(500)).await.unwrap_err();
        assert!(matches!(err, DaemonError::Timeout { .. }), "{err}");
        assert!(started.elapsed() < Duration::from_secs(10));
    }
}
