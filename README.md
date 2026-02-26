# Evolutionary Cognitive System

A self-adaptive, autonomous cognitive system built with a high-performance **Rust core** and a modular **6-layer Python cognitive architecture**.

## 🚀 Key Features
- **High-Performance Backplane**: Secure logging (`EventLogger`) and encrypted storage (`SecureStorage`) implemented in Rust for tamper-proof auditing.
- **6-Layer Cognition**:
  1. **Memory**: Dual-stage (STM/LTM) with vectorized pattern matching.
  2. **Scenario Analysis**: Probabilistic future state forecasting.
  3. **Meta-cognition**: Self-monitoring and dynamic parameter tuning.
  4. **Predictive Analytics**: Temporal trend analysis and anomaly detection.
  5. **Cyber Protection**: Real-time state integrity and adversarial noise detection.
  6. **Decision Intelligence**: Executive action selection (Stabilize, Explore, Defend, Optimize).
- **Sub-10ms Latency**: Entire cognitive stack is optimized with NumPy vectorization.
- **Resilient Design**: Z-score sensory validation and robust error boundaries.

## 📁 Project Structure
- `rust_core/`: Rust source for security and persistence.
- `ai_layer/`: Python implementation of the 6 cognitive layers.
  - `main.py`: The central cognitive loop.
  - `vision.py` & `audio.py`: Sensory acquisition and feature extraction.
  - `memory.py`, `scenario.py`, `meta.py`, `analytics.py`, `protection.py`, `decision.py`: The 6 architectural layers.

## 🛠 Installation
1. **Dependencies**:
   ```powershell
   pip install numpy opencv-python maturin
   ```
2. **Build Rust Core**:
   ```powershell
   cd rust_core
   maturin develop --release
   ```

## ⚡ Usage
Run the main cognitive loop:
```powershell
python ai_layer/main.py
```

## 🔍 Verification
The agent provides real-time terminal feedback on sensory metrics, memory recall status, and executive commands. Detailed security and system events are logged to `agent_events.log`.
