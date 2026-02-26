use pyo3::prelude::*;

mod event_logger;
mod secure_storage;

/// Evolutionary Cognitive Agent Core Library
#[pymodule]
fn rust_core(_py: Python, m: &PyModule) -> PyResult<()> {
    m.add_class::<event_logger::EventLogger>()?;
    m.add_class::<secure_storage::SecureStorage>()?;
    Ok(())
}
