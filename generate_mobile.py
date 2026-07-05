from pathlib import Path
import cairosvg

base = Path('/opt/data/tw-active-etf-cooling-chain')
(base / 'png').mkdir(exist_ok=True)
font = 'WenQuanYi Zen Hei, DejaVu Sans, sans-serif'

css = f"""
<style>
  .bg {{ fill:#0b1020; }}
  .chrome {{ fill:#f7f7f7; }}
  .panel {{ fill:#11162a; stroke:#2c3456; stroke-width:2; }}
  .soft {{ fill:#141b34; stroke:#283252; stroke-width:2; }}
  .title {{ font-family:{font}; font-size:38px; font-weight:900; fill:#ffffff; letter-spacing:.2px; }}
  .subtitle {{ font-family:{font}; font-size:17px; fill:#cbd5e1; }}
  .small {{ font-family:{font}; font-size:15px; fill:#94a3b8; }}
  .tiny {{ font-family:{font}; font-size:12px; fill:#94a3b8; }}
  .label {{ font-family:{font}; font-size:17px; font-weight:800; fill:#eef2ff; }}
  .metric {{ font-family:{font}; font-size:18px; fill:#f8fafc; }}
</style>
"""

left_lines = [
    '00981A：奇鋐 4.84%、健策 2.62%',
    '00982A：奇鋐 2.04%、高力 0.94%',
    '00980A：奇鋐 2.03%、健策 2.97%、高力 1.77%',
]

right_lines = [
    ('#22d3ee','rgba(8,51,68,.24)','奇鋐 3017','伺服器散熱 / 水冷'),
    ('#22d3ee','rgba(8,51,68,.24)','健策 3653','均熱片 / 熱管理'),
    ('#22d3ee','rgba(8,51,68,.24)','高力 8996','熱交換 / 熱處理'),
    ('#34d399','rgba(6,78,59,.22)','廣達 2382','AI 伺服器 ODM'),
    ('#34d399','rgba(6,78,59,.22)','鴻海 2317','伺服器整機 / 機構件'),
    ('#34d399','rgba(6,78,59,.22)','緯穎 6669','雲端伺服器 OEM/ODM'),
    ('#a78bfa','rgba(76,29,149,.22)','台積電 2330','晶圓代工 / AI 製程'),
    ('#a78bfa','rgba(76,29,149,.22)','聯發科 2454','IC 設計 / 邊緣運算'),
    ('#a78bfa','rgba(76,29,149,.22)','旺矽 6223','探針卡 / 測試設備'),
    ('#a78bfa','rgba(76,29,149,.22)','穎崴 6515','測試介面 / 探針測試'),
    ('#fbbf24','rgba(120,53,15,.22)','欣興 3037','ABF 載板 / PCB'),
    ('#fbbf24','rgba(120,53,15,.22)','南電 8046','ABF 載板 / 封裝材料'),
]


def build_svg(weighted: bool) -> str:
    title_end = '｜ETF 持股比例' if weighted else ''
    left_title = 'ETF 持股比例視角' if weighted else '主動型 ETF 持股視角'
    left_sub = '三檔主動型 ETF 的散熱持股' if weighted else '散熱 / 伺服器供應鏈相關持股'

    parts = []
    parts.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1170 2532">')
    parts.append('<defs>')
    parts.append('<pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#1b2440" stroke-width=".6"/></pattern>')
    parts.append('<marker id="aC" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#22d3ee"/></marker>')
    parts.append('<marker id="aG" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#34d399"/></marker>')
    parts.append('<marker id="aV" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#a78bfa"/></marker>')
    parts.append('<marker id="aA" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#fbbf24"/></marker>')
    parts.append('</defs>')
    parts.append(css)
    parts.append('<rect x="0" y="0" width="1170" height="2532" class="bg"/>')
    parts.append('<rect x="0" y="0" width="1170" height="2532" fill="url(#grid)" opacity=".7"/>')
    parts.append('<rect x="0" y="0" width="1170" height="82" class="chrome"/>')
    parts.append(f'<text x="46" y="45" fill="#111827" font-family="{font}" font-size="28" font-weight="700">13:34</text>')
    parts.append(f'<text x="58" y="126" fill="#f8fafc" font-family="{font}" font-size="30" font-weight="900">散熱股 + 伺服器供應鏈關聯圖{title_end}</text>')
    parts.append('<rect x="58" y="146" width="54" height="6" rx="3" fill="#34d399"/>')
    parts.append('<rect x="42" y="164" width="1086" height="220" rx="34" class="soft" fill="#0d1224" stroke="#202846"/>')
    parts.append('<text x="62" y="227" class="title">散熱股 + 伺服器供應鏈</text>')
    parts.append('<text x="62" y="266" class="title">關聯圖</text>')
    parts.append('<text x="62" y="314" class="subtitle">以你剛剛追蹤的主動型 ETF 持股為起點，將「散熱族群」放入 AI 伺服器供應鏈中，方便看出哪些股票同時屬於散熱、PCB/載板、測試、封裝與伺服器機構件等關鍵環節。此圖為產業關係示意，非正式投資建議。</text>')
    parts.append('<text x="945" y="250" class="small">資料視角：</text>')
    parts.append('<text x="945" y="278" class="small">主動型 ETF 持股快照 +</text>')
    parts.append('<text x="945" y="305" class="small">供應鏈分類</text>')
    parts.append('<rect x="50" y="415" width="1070" height="925" rx="32" class="panel" fill="#10162a" stroke="#26314f"/>')
    parts.append('<rect x="74" y="450" width="270" height="172" rx="22" class="soft" fill="#11192f" stroke="#2ad3c5"/>')
    parts.append(f'<text x="96" y="488" class="label">{left_title}</text>')
    parts.append(f'<text x="96" y="521" class="small">{left_sub}</text>')
    y = 557
    for line in left_lines:
        parts.append(f'<text x="96" y="{y}" class="metric">{line}</text>')
        y += 34

    chain_boxes = [
        (402,452,260,96,'#13263a','#34d399','AI 伺服器 / OEM / ODM','雲端伺服器、AI Server'),
        (402,575,260,96,'#1d1a38','#a78bfa','PCB / 載板 / 連接','高速傳輸、載板、訊號互連'),
        (402,698,260,96,'#2a2312','#fbbf24','IC 設計 / ASIC / 驗證','CPU、GPU、測試與驗證平台'),
        (402,821,260,96,'#13263a','#34d399','封裝 / 測試 / 驗證','CoWoS、封測、探針卡'),
        (402,944,260,96,'#13263a','#22d3ee','散熱模組 / 水冷 / 熱管理','風冷、均熱板、熱導管'),
    ]
    for x,y,w,h,fill,stroke,t1,t2 in chain_boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" class="soft" fill="{fill}" stroke="{stroke}"/>')
        parts.append(f'<text x="{x+24}" y="{y+38}" class="label">{t1}</text>')
        parts.append(f'<text x="{x+24}" y="{y+68}" class="small">{t2}</text>')

    positions = [(744,452),(930,452),(744,548),(930,548),(744,644),(930,644),(744,740),(930,740),(744,836),(930,836),(744,932),(930,932)]
    for (x,y),(stroke,fill,title,sub) in zip(positions, right_lines):
        parts.append(f'<rect x="{x}" y="{y}" width="166" height="72" rx="16" class="soft" fill="{fill}" stroke="{stroke}"/>')
        parts.append(f'<text x="{x+16}" y="{y+29}" class="label" font-size="16">{title}</text>')
        parts.append(f'<text x="{x+16}" y="{y+52}" class="tiny">{sub}</text>')

    arrows = [
        ('M344 531 C 372 531, 370 500, 402 500', '#22d3ee', 'aC'),
        ('M344 566 C 372 566, 370 620, 402 620', '#22d3ee', 'aV'),
        ('M344 601 C 372 601, 370 983, 402 983', '#22d3ee', 'aC'),
        ('M662 500 C 698 500, 700 488, 744 488', '#34d399', 'aG'),
        ('M662 522 C 710 522, 790 488, 930 488', '#34d399', 'aG'),
        ('M662 623 C 702 623, 700 584, 744 584', '#a78bfa', 'aV'),
        ('M662 645 C 712 645, 790 584, 930 584', '#a78bfa', 'aV'),
        ('M662 746 C 702 746, 700 680, 744 680', '#fbbf24', 'aA'),
        ('M662 768 C 712 768, 790 680, 930 680', '#fbbf24', 'aA'),
        ('M662 869 C 702 869, 700 776, 744 776', '#34d399', 'aG'),
        ('M662 891 C 712 891, 790 776, 930 776', '#34d399', 'aG'),
        ('M662 992 C 702 992, 700 872, 744 872', '#22d3ee', 'aC'),
        ('M662 1014 C 712 1014, 790 872, 930 872', '#22d3ee', 'aC'),
    ]
    for d,c,a in arrows:
        parts.append(f'<path d="{d}" stroke="{c}" stroke-width="2.4" fill="none" marker-end="url(#{a})"/>')

    parts.append('<rect x="68" y="1330" width="1038" height="112" rx="24" class="panel" fill="#0f172a" stroke="#26314f"/>')
    parts.append('<text x="94" y="1368" class="label">這張圖怎麼看</text>')
    parts.append('<text x="94" y="1402" class="small">這不是單純的「散熱股清單」，而是把散熱股放進 AI 伺服器鏈條裡看：散熱 → 伺服器整機/ODM → 晶片/測試 → 載板/PCB</text>')
    parts.append('<rect x="68" y="1468" width="1038" height="280" rx="24" class="panel" fill="#0f172a" stroke="#26314f"/>')
    parts.append('<text x="96" y="1508" class="label">ETF 持股提示</text>')
    parts.append('<text x="96" y="1542" class="small">你前面查到的主動型 ETF 中，散熱股的曝光點如下：</text>')
    parts.append('<text x="96" y="1586" class="metric">• 00981A：奇鋐 4.84%、健策 2.62%、高力 0.00%</text>')
    parts.append('<text x="96" y="1630" class="metric">• 00982A：奇鋐 2.0412%、高力 0.9428%</text>')
    parts.append('<text x="96" y="1674" class="metric">• 00980A：奇鋐 2.03%、健策 2.97%、高力 1.77%</text>')
    parts.append('<text x="96" y="1724" class="small">藍＝散熱｜綠＝伺服器 ODM/OEM｜紫＝晶片/測試｜黃＝載板/PCB</text>')
    parts.append('<text x="96" y="1762" class="tiny">註：此圖聚焦散熱族群與伺服器供應鏈的關聯，不等於完整持股清單。</text>')
    parts.append('</svg>')
    return ''.join(parts)

for weighted, prefix in [(False, 'mobile-cooling-server-chain'), (True, 'mobile-cooling-server-chain-weighted')]:
    svg = build_svg(weighted)
    (base / f'{prefix}.svg').write_text(svg, encoding='utf-8')
    (base / f'{prefix}.html').write_text(f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{"散熱股 + 伺服器供應鏈關聯圖｜ETF 持股比例" if weighted else "散熱股 + 伺服器供應鏈關聯圖"}</title><style>html,body{{margin:0;background:#020617}}img{{display:block;width:100%;height:auto}}</style></head><body><img alt="{prefix}" src="{prefix}.svg"></body></html>', encoding='utf-8')
    cairosvg.svg2png(bytestring=svg.encode('utf-8'), write_to=str(base / 'png' / f'{prefix}.png'), output_width=1440, output_height=2532)

print('generated')