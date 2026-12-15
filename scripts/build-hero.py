"""Embed the official logo artwork in the self-contained README hero."""

from pathlib import Path
import re
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
SVG_NAMESPACE = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NAMESPACE)

logo = ET.parse(ROOT / "assets/brand/NABVBL-05C-cobalt.svg").getroot()
logo.set("x", "634")
logo.set("y", "81")
logo.set("width", "232")
logo.set("height", "232")
embedded = ET.tostring(logo, encoding="unicode")
embedded = re.sub(r' xmlns="[^"]+"', "", embedded, count=1)

hero = f"""<svg xmlns="{SVG_NAMESPACE}" width="900" height="336" viewBox="0 0 900 336" role="img" aria-labelledby="title desc">
  <title id="title">Mohd Nabil — Software. Systems. Security.</title>
  <desc id="desc">An editorial title on obsidian with the official cobalt NABVBL mark on a pale drafting field.</desc>
  <defs>
    <clipPath id="frame"><rect width="900" height="336" rx="12"/></clipPath>
    <clipPath id="mark-field"><rect x="600" width="300" height="336"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <path fill="#11151E" d="M0 0h900v336H0z"/>
    <path fill="#2854D8" d="M0 0h600v7H0z"/>
    <g clip-path="url(#mark-field)">
      <path fill="#E8EDFA" d="M600 0h300v336H600z"/>
      <g fill="none" stroke="#2854D8">
        <path opacity=".19" d="M600 55h300M600 276h300M648 0v336M852 0v336"/>
        <path opacity=".28" d="M600 85c125 0 138 192 300 192M600 62c145 0 155 192 300 192"/>
        <path opacity=".65" d="M642 55h12m-6-6v12m198 215h12m-6-6v12"/>
      </g>
      {embedded}
    </g>
    <g font-family="system-ui, 'Segoe UI', sans-serif">
      <text x="46" y="69" fill="#BCC8E2" font-size="22" font-weight="650" letter-spacing="4">NABVBL</text>
      <path d="M46 99h492" stroke="#3D4A65"/>
      <text x="43" y="191" fill="#F4F6FB" font-size="77" font-weight="740" letter-spacing="-3.5">Mohd Nabil</text>
      <text x="47" y="252" fill="#CAD7F7" font-size="42" font-weight="480" letter-spacing="-1.3">Software. Systems. Security.</text>
      <path d="M47 288h53" stroke="#527AFF" stroke-width="3"/>
    </g>
  </g>
</svg>
"""

(ROOT / "assets/hero/cobalt-editorial.svg").write_text(hero, encoding="utf-8", newline="\n")
