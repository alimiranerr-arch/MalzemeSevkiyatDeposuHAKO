# DIGI-CAT prototype v0.1

2D dijital kedi simülasyonu (Python + Pygame). **Basit, kural tabanlı bir davranış
prototipidir; gerçek bir kedi beynini modellemez ve bilinç iddiası taşımaz.**

## Çalıştırma
    pip install -r requirements.txt
    python main.py                                   # pencereli
    python main.py --headless --steps 9000 --seed 1  # pencere yok, özet çıktı
    python -m unittest discover -s tests -v          # testler (pygame gerekmez)

Pencere tuşları: ESC çıkış, SPACE duraklat, YUKARI/AŞAĞI hız, S hafızayı kaydet.

## Mimari
| Modül | Sorumluluk | Genişletme noktası |
|---|---|---|
| `world.py` | mama / oyuncak / dinlenme alanı | yeni nesne türleri, engeller |
| `cat.py` | konum + açlık, enerji, merak, stres | yeni iç değişkenler |
| `perception.py` | görüş yarıçapı → `Observation` | sensör gürültüsü, NN girdi vektörü |
| `brain.py` | `Brain.decide(obs) -> Intent` | öğrenen politika, sinir ağı |
| `memory.py` | JSON epizot kaydı + niyet istatistikleri | Q-tablosu, replay buffer |
| `simulation.py` | headless çekirdek (algı→karar→eylem→dinamik) | |
| `ui.py` | yalnızca çizim ve girdi | |

Ödül sinyali: epizot boyunca `wellbeing` değişimi (`CatState.wellbeing`).
Şu an hafıza yalnızca **kaydeder**; kararları etkilemez.
