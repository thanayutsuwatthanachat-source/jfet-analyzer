# Lab 05 · Step 7 — ตรวจผลโปรแกรมกับสมการ JFET

**ผ่าน 6/6 กรณี** จากการรัน CLI 7 ครั้ง (J6 แยกทดสอบอินพุตผิดสองแบบ)

ผลจากการรันด้วย Python 3.12.7 และ Matplotlib 3.11.2 โดยผู้ช่วย AI ผู้เรียนสามารถรันซ้ำด้วย `python -m unittest -v` และ `python analyze.py` ตามตัวเลือกด้านล่าง

ค่าตั้งต้น IDSS = 8 mA, VP = −4 V, VGS = −2 V, VDD = 15 V, RD = 2 kΩ, RS = 1 kΩ

| Case | Input ต่อท้าย `python analyze.py` | Expected จากสมการหรือเงื่อนไข | Observed จากโปรแกรม | PASS/FAIL |
|---|---|---|---|---|
| J1 | `--vgs 0` | ID = IDSS = 8 mA | ID = 8 mA | PASS |
| J2 | `--vgs -4` | VGS = VP, ID = 0 mA | ID = 0 mA (cutoff) | PASS |
| J3 | `--vgs -2` | ID = 2 mA | 2 mA | PASS |
| J4 | `--vdd 15` | 2 mA, −2 V, 9 V ผ่าน | Saturation: IDQ = 2 mA, VGSQ = −2 V, VDSQ = 9 V | PASS |
| J5 | `--vdd 6` | VDS = 0 V < 2 V ต้องเตือนและไม่รับรอง Q-point | `WARNING: Model not applicable. No verified Q-point.` | PASS |
| J6 | `--vp 0` และ `--vgs 1` แยกรัน | ปฏิเสธทั้งสองครั้ง | `VP must be finite and < 0 V` และ `VGS must be finite and <= 0 V` (exit code 2 ทั้งคู่) | PASS |

J1–J3 อ่านค่า ID จากบรรทัด `Transfer` ส่วน J4–J5 ตรวจผล Self-Bias แยกต่างหาก เพราะ `--vgs` เป็นจุดอ่านบนกราฟ ไม่ใช่แรงดัน VGSQ ที่วงจรกำหนด

## ตรวจเทียบด้วยสมการ

### J1–J3: Transfer

ใช้สมการ Shockley `ID = IDSS(1 − VGS/VP)²` เมื่อ VP ≤ VGS ≤ 0 และสมมติว่าอยู่ในย่าน saturation

- J1: ID = 8(1 − 0/(−4))² = 8 mA
- J2: ID = 8(1 − (−4)/(−4))² = 0 mA ที่ขอบ cutoff
- J3: ID = 8(1 − (−2)/(−4))² = 8(0.5)² = 2 mA

ผลต่างสัมบูรณ์ระหว่างค่าที่โปรแกรมแสดงกับค่าคำนวณเท่ากับ 0 mA ทั้งสามกรณี

### J4–J5: Self-Bias และย่านทำงาน

เมื่อ Gate ต่อลงกราวด์และ IG ≈ 0 ใช้ `VGS = −ID·RS` และ `VDS = VDD − ID·(RD + RS)` โดย mA × kΩ = V

**J4:** ให้ x เป็นตัวเลขกระแสใน mA เมื่อ RS = 1 kΩ จะได้ VGS = −x V ดังนั้น

```text
x = 8(1 − x/4)²
x² − 10x + 16 = 0
(x − 2)(x − 8) = 0
```

ตัดราก 8 mA เพราะ VGS = −8 V ต่ำกว่า VP จึงเหลือ 2 mA และ VGSQ = −2 V
คำนวณ VDSQ = 15 − 2(2 + 1) = 9 V มากกว่า VGSQ − VP = 2 V จึงยอมรับจุดนี้

**J5:** เมื่อลด VDD เหลือ 6 V ค่าที่ลองแทนให้ VDS = 6 − 2(2 + 1) = 0 V ต่ำกว่า 2 V จึงใช้รากนี้ทำนายกระแสจริงไม่ได้ ขอบเขตพอดีอยู่ที่ VDD = 8 V ซึ่งทดสอบแล้วว่าผ่าน

ผลจาก `python analyze.py --vdd 6`:

```text
Transfer: VGS = -2 V, ID = 2 mA (saturation assumed)
WARNING: Model not applicable. No verified Q-point.
Candidate VDS = 0 V < VGS - VP = 2 V
```

ดังนั้น 2 mA ในบรรทัดแรกเป็นค่าบนกราฟภายใต้สมมติฐาน saturation ไม่ใช่ IDQ ที่ยืนยันได้สำหรับวงจร 6 V
