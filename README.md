# Mae Chan 3D Rooftop Solar Cadastre (Interactive Web-GIS)

**ชื่อดุษฎีนิพนธ์ (TH):** การตรวจหาหลังคาด้านบนแบบอัตโนมัติเพื่อประเมินศักยภาพการผลิตไฟฟ้าจากพลังงานแสงอาทิตย์บนหลังคาโดยใช้การทำแผนที่มาตราส่วนใหญ่ด้วยอากาศยานไร้นักบินและการเรียนรู้เชิงลึก  
**Thesis Title (EN):** Automatic Rooftop Detection for Assessment of Solar Photovoltaic Potential Using UAV Large Scale Mapping and Deep Learning  

**ผู้วิจัย (Author):** ธีรศักดิ์ อุปการ (Theerasak Ooppakarn)  
**อาจารย์ที่ปรึกษาหลัก (Advisor):** ผศ. ดร. สวรินทร์ ฤกษ์อยู่สุข (Asst. Prof. Dr. Sawarin Lerk-u-suke)  
**สังกัด (Affiliation):** สาขาวิชาภูมิสารสนเทศประยุกต์ คณะเทคโนโลยีสารสนเทศและการสื่อสาร มหาวิทยาลัยพะเยา (University of Phayao, Thailand)

---

## Key Highlights — Mae Chan Municipality, Chiang Rai (2.223 km²)
* **UAV Photogrammetry:** 5 cm GSD orthomosaic & DSM (`16,990` raw images, `16` Static GNSS GCPs, horizontal/vertical residual RMSE `5.03 / 4.90 cm`)
* **GeoAI Roof-Facet Segmentation:** `ConvNeXt V2-Tiny UPerNet` on 7-channel inputs (`RGB + Anti-Sagging CSF nDSM + Cyclic Aspect + Slope`) under 3-Fold Spatial Block CV (`mIoU = 0.761 ± 0.038`, `BIoU = 0.454`, `OA = 95.14%`)
* **3D Solar Cadastre (Duffie & Beckman 2013, `PR = 0.78`):**
  * **7,926** solar-eligible roof facets (`2,023` buildings), net usable 3D area `324,185.6 m²`
  * Total technical potential: **64.84 MWp** | **89.20 GWh/yr** | **401.42 M THB/yr** (self-consumption) | **44,575 tCO₂/yr**
  * Practical installable potential (`≥ 3.0 kWp`): **60.26 MWp** (`4,891` facets), geometrically cross-validated via **2D Oriented PV Panel-Packing (`550 Wp`, `≥ 5` panels)** = **109,989 panels** on **4,041 facets** (**60.49 MWp**, `0.38%` delta)
* **Interactive Web-GIS Features:** High-resolution feathered UAV orthomosaic tiles (`z14–z20`), 4 basemaps, PEA People's Solar capacity-tier filter (`3–5 / 5–10 / >10 kWp`), toggleable `550 Wp` simulated panel polygons, and per-facet/per-building monthly self-consumption (`4.50 THB/kWh`) vs. feed-in (`2.20 THB/kWh`) calculator.
