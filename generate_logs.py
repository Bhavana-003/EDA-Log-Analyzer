"""Create synthetic EDA-style logs and labelled training messages."""
import random
import pandas as pd

TEMPLATES = {
    "timing": ["Setup violation on path {s}, slack -0.{n} ns", "Hold time violated at register {s}", "Clock {s} has negative slack of -0.{n} ns"],
    "syntax": ["Syntax error near '{s}' at line {n}", "Undeclared identifier '{s}' at line {n}", "Missing semicolon in module {s}"],
    "connectivity": ["Port {s} is unconnected", "Net {s} has multiple drivers", "Floating input pin on instance {s}"],
    "license": ["License checkout failed for feature {s}", "License server not responding after {n} retries", "No available license seats for {s}"],
    "memory": ["Out of memory while elaborating {s}", "Memory allocation of {n} MB failed", "Process exceeded memory limit in stage {s}"],
}
NAMES = ["alu", "fifo_ctrl", "clk_core", "u_dma", "data_bus", "synth", "uart_tx"]

def message(category):
    return random.choice(TEMPLATES[category]).format(s=random.choice(NAMES), n=random.randint(1, 99))

if __name__ == "__main__":
    random.seed(42)
    rows = [(message(c), c) for c in TEMPLATES for _ in range(80)]
    pd.DataFrame(rows, columns=["message", "category"]).to_csv("training_data.csv", index=False)
    with open("sample.log", "w") as f:
        for minute in range(120):
            burst = 60 <= minute < 65          # injected failure spike
            for _ in range(12 if burst else random.randint(1, 3)):
                level = random.choices(["INFO", "WARNING", "ERROR"], [1, 2, 7] if burst else [7, 2, 1])[0]
                text = "Stage completed" if level == "INFO" else message(random.choice(list(TEMPLATES)))
                f.write(f"2026-01-15 {10 + minute // 60:02d}:{minute % 60:02d}:{random.randint(0, 59):02d} {level}: {text}\n")
