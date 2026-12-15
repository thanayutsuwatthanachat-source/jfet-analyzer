# JFET Analyzer · ENG29 2121 Lab 05

วิเคราะห์ N-channel JFET แบบ DC ด้วย Python ดูกราฟ Transfer และตรวจว่าจุดทำงาน Self-Bias อยู่ในช่วงที่ใช้สมการ Shockley ได้หรือไม่

![กราฟ Transfer และจุดทำงานสำหรับ VDD 15 V](outputs/transfer_curve.png)

## ติดตั้งและรัน

ทดสอบด้วย Python 3.12 จากโฟลเดอร์โปรเจกต์

```bash
git clone https://github.com/thanayutsuwatthanachat-source/jfet-analyzer.git
cd jfet-analyzer
python -m pip install -r requirements.txt
python analyze.py --idss 8 --vp -4 --vgs -2 --vdd 15 --rd 2 --rs 1
```

ผลเมื่อใช้ค่าเริ่มต้นเดียวกับ `python analyze.py`:

```text
Transfer: VGS = -2 V, ID = 2 mA (saturation assumed)
Saturation: IDQ = 2 mA, VGSQ = -2 V, VDSQ = 9 V
Plot: outputs/run.png
```

`--vgs` เลือกจุดอ่านกระแสบนกราฟ ส่วน VGSQ คำนวณจากวงจรเอง ใช้ mA, kΩ และ V ตลอดโปรแกรม

```bash
python analyze.py --vdd 6
python analyze.py --idss 12 --sweep -5 0 --output outputs/comparison.png
python analyze.py --help
python -m unittest -v
```

ที่ 6 V จะเห็น `WARNING` และไม่มีจุด Q บนกราฟ เพราะแรงดันไม่พอสำหรับ saturation กราฟยังแสดงความสัมพันธ์ทางทฤษฎี ไม่ใช่ค่ากระแสจริงในย่าน ohmic

## เอกสาร

- [แนวคิดและข้อเสนอจาก AI](docs/ideas.md)
- [ข้อกำหนด หน่วย และแผนภาพ](docs/design.md)
- [ผลทดสอบและวิธีตรวจด้วยมือ](docs/validation.md)
