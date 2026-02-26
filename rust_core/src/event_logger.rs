use pyo3::prelude::*;
use chrono::Utc;
use serde::{Deserialize, Serialize};
use std::fs::OpenOptions;
use std::io::Write;
use std::path::PathBuf;

#[derive(Serialize, Deserialize)]
struct LogEvent {
    timestamp: String,
    level: String,
    component: String,
    message: String,
}

#[pyclass]
pub struct EventLogger {
    log_file_path: PathBuf,
}

#[pymethods]
impl EventLogger {
    #[new]
    pub fn new(path: String) -> Self {
        EventLogger {
            log_file_path: PathBuf::from(path),
        }
    }

    pub fn log(&self, level: &str, component: &str, message: &str) -> PyResult<()> {
        let event = LogEvent {
            timestamp: Utc::now().to_rfc3339(),
            level: level.to_string(),
            component: component.to_string(),
            message: message.to_string(),
        };

        let serialized = serde_json::to_string(&event).unwrap();
        
        let mut file = OpenOptions::new()
            .create(true)
            .append(true)
            .open(&self.log_file_path)?;

        writeln!(file, "{}", serialized)?;
        Ok(())
    }
}
