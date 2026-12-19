from pathlib import Path
import cairosvg

out = Path(__file__).parent / 'assets'
out.mkdir(exist_ok=True)
styles = [
('sd40_2.png','#b51f2b','#e7e7e7','SD40-2',False),
('sd40t2.png','#1d4d86','#d9dfe5','SD40T-2',True),
('gp40.png','#176b42','#d9e2d9','GP40',False),
('dash8_40cw.png','#244b83','#e9c83c','DASH 8-40CW',False)
]
for filename, body, accent, label, tunnel in styles:
    nose = '#20242a'
    cab = f'<path d="M90 110 L90 45 Q90 31 106 31 L180 31 L205 110 Z" fill="{body}" stroke="#15191d" stroke-width="3"/><path d="M106 43 L143 43 L143 83 L101 83 Z" fill="#9cc8dc" stroke="#1b2229" stroke-width="4"/><path d="M151 43 L177 43 L193 83 L151 83 Z" fill="#9cc8dc" stroke="#1b2229" stroke-width="4"/>'
    if filename == 'dash8_40cw.png':
        cab = f'<path d="M65 110 L65 51 Q68 30 92 30 L184 30 L211 110 Z" fill="{body}" stroke="#15191d" stroke-width="3"/><path d="M84 43 L128 43 L128 82 L78 82 Z" fill="#9cc8dc" stroke="#1b2229" stroke-width="4"/><path d="M138 43 L177 43 L196 82 L138 82 Z" fill="#9cc8dc" stroke="#1b2229" stroke-width="4"/>'
    side_start = 180 if filename != 'dash8_40cw.png' else 185
    roof = '<rect x="185" y="23" width="48" height="11" rx="3" fill="#252a30"/><rect x="420" y="20" width="60" height="13" rx="3" fill="#252a30"/><rect x="515" y="25" width="35" height="8" rx="3" fill="#252a30"/>'
    vents = ''.join(f'<rect x="{x}" y="51" width="{w}" height="40" rx="2" fill="#222a31" stroke="#bbc2c8" stroke-width="1"/>' for x,w in [(235,40),(285,36),(330,42),(380,34),(445,28),(490,18)])
    if tunnel:
        vents += '<rect x="465" y="47" width="85" height="48" fill="#151a20" stroke="#b8c2cb" stroke-width="2"/><path d="M470 52 V91 M480 52 V91 M490 52 V91 M500 52 V91 M510 52 V91 M520 52 V91 M530 52 V91 M540 52 V91" stroke="#b8c2cb" stroke-width="2"/>'
    wheel_count = 6 if filename != 'gp40.png' else 4
    centers = [150,205,260,445,500,555] if wheel_count == 6 else [175,245,465,535]
    wheels = ''.join(f'<circle cx="{x}" cy="133" r="23" fill="#171b20" stroke="#6f777d" stroke-width="3"/><circle cx="{x}" cy="133" r="13" fill="#40474e" stroke="#aeb6bc" stroke-width="2"/><circle cx="{x}" cy="133" r="4" fill="#c6cbd0"/>' for x in centers)
    trucks = '<path d="M115 111 H290 L278 150 H125 Z M410 111 H590 L578 150 H420 Z" fill="#252a30" stroke="#111519" stroke-width="3"/>'
    if wheel_count == 4:
        trucks = '<path d="M135 111 H280 L270 150 H145 Z M425 111 H570 L560 150 H435 Z" fill="#252a30" stroke="#111519" stroke-width="3"/>'
    handrails = '<path d="M80 105 H605 M80 105 V119 M605 105 V119" stroke="#e7c85a" stroke-width="3" fill="none"/>'
    body_shape = f'<path d="M45 108 L65 108 L65 91 L85 91 L85 110 L{side_start} 110 L{side_start} 34 L570 34 L590 47 L620 47 L620 110 L640 110 L640 119 L45 119 Z" fill="{body}" stroke="#111519" stroke-width="3"/>'
    if filename == 'gp40.png':
        body_shape = f'<path d="M45 108 L65 108 L65 91 L85 91 L85 110 L180 110 L180 35 L560 35 L585 49 L620 49 L620 110 L640 110 L640 119 L45 119 Z" fill="{body}" stroke="#111519" stroke-width="3"/>'
    details = f'<rect x="65" y="111" width="555" height="7" fill="{accent}"/><rect x="300" y="119" width="120" height="14" rx="3" fill="#30363c"/><text x="360" y="80" font-family="Arial" font-size="18" font-weight="bold" text-anchor="middle" fill="{accent}">{label}</text><rect x="590" y="54" width="28" height="28" fill="#20262d" stroke="{accent}" stroke-width="2"/><circle cx="630" cy="97" r="5" fill="#f6df79"/>'
    image = f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="180" viewBox="0 0 680 180"><g>{roof}{body_shape}{cab}{vents}{details}{trucks}{wheels}{handrails}<path d="M38 119 H650" stroke="#171b20" stroke-width="5"/><path d="M30 110 H45 M640 110 H657" stroke="#aeb6bc" stroke-width="5"/></g></svg>'''
    cairosvg.svg2png(bytestring=image.encode(), write_to=str(out / filename), output_width=1360, output_height=360)
