# ผลตรวจสอบ Lab 05

ผลจากการรันด้วย Python 3.12.7 และ Matplotlib 3.11.2 โดยผู้ช่วย AI ผู้เรียนสามารถรันซ้ำด้วย `python -m unittest -v` และ `python analyze.py` ตามตัวเลือกด้านล่าง

ค่าตั้งต้น IDSS = 8 mA, VP = −4 V, VGS = −2 V, VDD = 15 V, RD = 2 kΩ, RS = 1 kΩ

| Case | Input ที่เปลี่ยน | Expected | Observed | ผล |
|---|---|---|---|---|
| J1 | `--vgs 0` | ID = IDSS | 8 mA | PASS |
| J2 | `--vgs -4` | Cutoff | 0 mA | PASS |
| J3 | `--vgs -2` | ID = 2 mA | 2 mA | PASS |
| J4 | `--vdd 15` | 2 mA, −2 V, 9 V ผ่าน | Saturation: IDQ = 2 mA, VGSQ = −2 V, VDSQ = 9 V | PASS |
| J5 | `--vdd 6` | แรงดันไม่พอ ต้องเตือน | WARNING: Model not applicable. Candidate VDS = 0 V < 2 V | PASS |
| J6 | `--vp 0` และ `--vgs 1` แยกรัน | ปฏิเสธทั้งสองครั้ง | `VP must be finite and < 0 V` และ `VGS must be finite and <= 0 V` | PASS |

J1–J3 ตรวจจากจุดแรก กลาง และสุดท้ายของชุดข้อมูลกราฟตามค่า VGS แต่ละกรณี เมื่อเปลี่ยน IDSS เป็น 12 mA ที่ −2 V ได้ 3 mA และที่ 0 V ได้ 12 mA

## ตรวจเทียบด้วยสมการ

**J3:** ที่ VGS = −2 V, ID = 8(1 − (−2)/(−4))² = 8(0.5)² = 2 mA

**J4:** ให้ x เป็นตัวเลขกระแสใน mA เมื่อ RS = 1 kΩ จะได้ VGS = −x V ดังนั้น

```text
x = 8(1 − x/4)²
x² − 10x + 16 = 0
(x − 2)(x − 8) = 0
```

ตัดราก 8 mA เพราะ VGS = −8 V ต่ำกว่า VP จึงเหลือ 2 mA และ VGSQ = −2 V
คำนวณ VDSQ = 15 − 2(2 + 1) = 9 V มากกว่า VGSQ − VP = 2 V จึงยอมรับจุดนี้

**J5:** เมื่อลด VDD เหลือ 6 V ค่าที่ลองแทนให้ VDS = 6 − 2(2 + 1) = 0 V ต่ำกว่า 2 V จึงใช้รากนี้ทำนายกระแสจริงไม่ได้ ขอบเขตพอดีอยู่ที่ VDD = 8 V ซึ่งทดสอบแล้วว่าผ่าน
