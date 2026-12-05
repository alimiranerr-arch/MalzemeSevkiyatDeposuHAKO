"""DIGI-CAT giriş noktası.

  python main.py                      # pencereli mod (pygame gerekir)
  python main.py --headless --steps 6000 --seed 1
"""
from __future__ import annotations

import argparse
import os

from digicat.config import Config
from digicat.memory import MemoryStore
from digicat.simulation import Simulation


def main() -> None:
    ap = argparse.ArgumentParser(description="DIGI-CAT prototype")
    ap.add_argument("--headless", action="store_true", help="pencere açmadan çalıştır")
    ap.add_argument("--steps", type=int, default=6000, help="headless adım sayısı (dt=1/30 s)")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--memory", default="digicat_memory.json")
    ap.add_argument("--reset-memory", action="store_true", help="mevcut hafıza dosyasını sil")
    args = ap.parse_args()

    if args.reset_memory and os.path.exists(args.memory):
        os.remove(args.memory)

    cfg = Config(seed=args.seed, memory_path=args.memory)
    memory = MemoryStore(cfg.memory_path, cfg.max_episodes, cfg.autosave_every)
    if memory.load_error:
        print(f"[uyarı] hafıza dosyası okunamadı ({memory.load_error}); boş hafızayla başlandı.")

    if args.headless:
        sim = Simulation(cfg, memory=memory)
        sim.run(args.steps)
        sim.close()
        print(f"Simülasyon süresi: {sim.time:.0f} s | toplam epizot: {memory.total_episodes()}")
        print("Son durum:", {k: round(v, 2) for k, v in sim.cat.state.snapshot().items()})
        for intent, st in sorted(memory.stats.items()):
            print(f"  {intent:8s} n={int(st['count']):4d}  ort. ödül={st['reward_sum']/st['count']:+.3f}")
    else:
        from digicat.ui import run_windowed
        run_windowed(cfg, memory)


if __name__ == "__main__":
    main()
