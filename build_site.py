#!/usr/bin/env python3
"""
Static SEO/AEO Page Generator for dndpointbuy.com.
Generates 3 core rule/comparison guides + 12 class build pages + sitemap.xml + robots.txt + llms.txt.
"""
import json
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(BASE_DIR, "site")
DOMAIN = "https://dndpointbuy.com"

COST_TABLE = {8: 0, 9: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 7, 15: 9}

CLASS_DATA = {
    "paladin": {
        "title": "Paladin Point Buy 5e & 2024 Guide (Best 27-Point Arrays)",
        "h1": "Paladin Point Buy 5e & 2024 Guide",
        "primary": "Strength & Charisma",
        "asi": "+2 STR, +1 CHA (17 STR, 16 CHA, 14 CON)",
        "preset": {"str": 15, "dex": 10, "con": 14, "int": 8, "wis": 10, "cha": 15, "bstr": 2, "bcha": 1},
        "why": "Paladins are famously Multi-Ability Dependent (MAD): you need Strength for heavy armor and melee hits, Charisma for Aura of Protection and spell DC, and Constitution for concentration and frontline HP. Dumping INT to 8 and leaving DEX/WIS at 10 lets you start with 17 STR, 16 CHA, and 14 CON.",
        "alt": "Hexblade/Pact-of-the-Blade dip or 2024 Magic Initiate (Shillelagh) builds can swap STR and DEX/CHA, dropping STR to 15 (for plate) or 13 and maxing CHA first."
    },
    "wizard": {
        "title": "Wizard Point Buy 5e & 2024 Guide (Optimal 27-Point Build)",
        "h1": "Wizard Point Buy 5e & 2024 Guide",
        "primary": "Intelligence & Constitution",
        "asi": "+2 INT, +1 CON (17 INT, 15 CON, 14 DEX)",
        "preset": {"str": 8, "dex": 14, "con": 14, "int": 15, "wis": 12, "cha": 8, "bint": 2, "bcon": 1},
        "why": "Wizards are Single-Ability Dependent (SAD). Maxing Intelligence to 17 sets up a Level 4 half-feat (Fey Touched, Telekinetic, or War Caster in 2024) for 18 INT. Keeping DEX at 14 maximizes Mage Armor AC (+5 with Shield) and initiative, while 15 CON sets up Resilient (CON).",
        "alt": "Bladesinger Wizards can shift 12 WIS to 10 and push DEX to 15 (+1) for 16 DEX / 17 INT."
    },
    "fighter": {
        "title": "Fighter Point Buy 5e & 2024 Guide (STR & DEX Builds)",
        "h1": "Fighter Point Buy 5e & 2024 Guide",
        "primary": "Strength (or Dexterity) & Constitution",
        "asi": "+2 STR, +1 CON (17 STR, 16 CON, 12 DEX)",
        "preset": {"str": 15, "dex": 12, "con": 15, "int": 8, "wis": 12, "cha": 8, "bstr": 2, "bcon": 1},
        "why": "Fighters get extra Ability Score Improvements at levels 6 and 14. Starting at 17 STR and 16 CON lets you take a +1 STR half-feat (Great Weapon Master, Heavy Armor Master, or Athlete in 2024) at Level 4 to hit 18 STR immediately.",
        "alt": "Archery / Crossbow Expert Fighters simply swap STR (15) and DEX (12) so DEX starts at 17."
    },
    "rogue": {
        "title": "Rogue Point Buy 5e & 2024 Guide (Best 27-Point Array)",
        "h1": "Rogue Point Buy 5e & 2024 Guide",
        "primary": "Dexterity & Constitution",
        "asi": "+2 DEX, +1 CON (17 DEX, 15 CON, 12 INT/WIS)",
        "preset": {"str": 8, "dex": 15, "con": 14, "int": 12, "wis": 12, "cha": 10, "bdex": 2, "bcon": 1},
        "why": "Every core Rogue feature—Stealth, Sleight of Hand, AC, Initiative, and Sneak Attack accuracy—runs on Dexterity. Starting at 17 DEX lets you grab a +1 DEX feat (Elven Accuracy, Piercer, or Skulker) at Level 4.",
        "alt": "Swashbuckler Rogues can move 12 INT to CHA (+2/+1) for higher Initiative and Persuasion; Arcane Tricksters keep 14 INT."
    },
    "cleric": {
        "title": "Cleric Point Buy 5e & 2024 Guide (Heavy & Medium Armor)",
        "h1": "Cleric Point Buy 5e & 2024 Guide",
        "primary": "Wisdom & Constitution",
        "asi": "+2 WIS, +1 CON (17 WIS, 15 CON, 14 STR)",
        "preset": {"str": 14, "dex": 10, "con": 14, "int": 8, "wis": 15, "cha": 10, "bwis": 2, "bcon": 1},
        "why": "Clerics rely on Wisdom for Spirit Guardians and spell DCs, plus Constitution for concentration checks on the frontline. Put 14 in DEX for medium armor (Half Plate) or 14–15 in STR for heavy armor domains.",
        "alt": "Medium-armor Clerics (Light, Trickery, Knowledge) should swap STR 14 and DEX 10 to reach 14 DEX."
    },
    "bard": {
        "title": "Bard Point Buy 5e & 2024 Guide (Optimal 27-Point Stats)",
        "h1": "Bard Point Buy 5e & 2024 Guide",
        "primary": "Charisma & Dexterity",
        "asi": "+2 CHA, +1 DEX (17 CHA, 15 DEX, 14 CON)",
        "preset": {"str": 8, "dex": 14, "con": 14, "int": 10, "wis": 10, "cha": 15, "bcha": 2, "bdex": 1},
        "why": "Charisma powers Bardic Inspiration uses and spell save DCs, while 14 CON protects concentration and 15 DEX supports Light Armor AC and Initiative.",
        "alt": "Valor or Swords Bards can apply +1/+1/+1 across CHA, DEX, and CON for balanced melee survivability."
    },
    "barbarian": {
        "title": "Barbarian Point Buy 5e & 2024 Guide (STR/DEX/CON)",
        "h1": "Barbarian Point Buy 5e & 2024 Guide",
        "primary": "Strength & Constitution",
        "asi": "+2 STR, +1 CON (17 STR, 16 CON, 14 DEX)",
        "preset": {"str": 15, "dex": 14, "con": 15, "int": 8, "wis": 10, "cha": 8, "bstr": 2, "bcon": 1},
        "why": "Barbarians need Strength for Reckless Attack, Constitution for HP and Unarmored Defense, and 14 Dexterity for Medium Armor (Half Plate) AC.",
        "alt": "If you dump INT/CHA to 8 and WIS to 10, 15/14/15/8/10/8 spends all 27 points with zero waste."
    },
    "warlock": {
        "title": "Warlock Point Buy 5e & 2024 Guide (Best 27-Point Build)",
        "h1": "Warlock Point Buy 5e & 2024 Guide",
        "primary": "Charisma & Constitution",
        "asi": "+2 CHA, +1 CON (17 CHA, 15 CON, 14 DEX)",
        "preset": {"str": 8, "dex": 14, "con": 14, "int": 10, "wis": 10, "cha": 15, "bcha": 2, "bcon": 1},
        "why": "Agonizing Blast and Pact Magic both scale off Charisma. Starting at 17 CHA sets up Fey Touched or Actor at Level 4, while 14 DEX and 15 CON keep you alive.",
        "alt": "2024 Pact of the Blade Warlocks use Charisma for weapon attacks too, making 17 CHA / 15 CON / 14 DEX optimal across all subclasses."
    },
    "sorcerer": {
        "title": "Sorcerer Point Buy 5e & 2024 Guide (27-Point Array)",
        "h1": "Sorcerer Point Buy 5e & 2024 Guide",
        "primary": "Charisma & Constitution",
        "asi": "+2 CHA, +1 CON (17 CHA, 15 CON, 14 DEX)",
        "preset": {"str": 8, "dex": 14, "con": 14, "int": 10, "wis": 10, "cha": 15, "bcha": 2, "bcon": 1},
        "why": "Sorcerers already have Constitution saving throw proficiency, so 15 CON + 14 DEX + 17 CHA gives elite concentration and spell DCs from Level 1.",
        "alt": "Draconic Sorcerers get built-in 13 + DEX AC (or 10 + DEX + CHA in 2024), making DEX and CHA even more valuable."
    },
    "ranger": {
        "title": "Ranger Point Buy 5e & 2024 Guide (DEX & WIS)",
        "h1": "Ranger Point Buy 5e & 2024 Guide",
        "primary": "Dexterity & Wisdom",
        "asi": "+2 DEX, +1 WIS (17 DEX, 16 WIS, 14 CON)",
        "preset": {"str": 8, "dex": 15, "con": 14, "int": 10, "wis": 15, "cha": 8, "bdex": 2, "bwis": 1},
        "why": "Rangers want 17 DEX for bows/finesse weapons and Medium Armor, 16 WIS for spell DCs and Perception, and 14 CON for Hunter's Mark concentration.",
        "alt": "2024 Druidic Warrior Rangers using Shillelagh can invert DEX (14) and WIS (17)."
    },
    "monk": {
        "title": "Monk Point Buy 5e & 2024 Guide (DEX/WIS/CON)",
        "h1": "Monk Point Buy 5e & 2024 Guide",
        "primary": "Dexterity & Wisdom",
        "asi": "+2 DEX, +1 WIS (17 DEX, 16 WIS, 14 CON)",
        "preset": {"str": 8, "dex": 15, "con": 14, "int": 8, "wis": 15, "cha": 10, "bdex": 2, "bwis": 1},
        "why": "Monk AC equals 10 + DEX + WIS, and Stunning Strike / Deflect Attacks rely on DEX and WIS. Starting at 17 DEX / 16 WIS / 14 CON gives 16 AC at Level 1.",
        "alt": "Grappler Monk builds in 2024 still use DEX for Unarmed Strikes, so keep DEX at 17."
    },
    "druid": {
        "title": "Druid Point Buy 5e & 2024 Guide (WIS & CON)",
        "h1": "Druid Point Buy 5e & 2024 Guide",
        "primary": "Wisdom & Constitution",
        "asi": "+2 WIS, +1 CON (17 WIS, 15 CON, 14 DEX)",
        "preset": {"str": 8, "dex": 14, "con": 14, "int": 10, "wis": 15, "cha": 10, "bwis": 2, "bcon": 1},
        "why": "Wild Shape replaces physical stats for Moon Druids, while caster Druids (Land, Stars, Sea) rely on 17 WIS, 15 CON, and 14 DEX for concentration and Medium Armor.",
        "alt": "Take War Caster or Resilient (CON) at Level 4 to lock down Conjure Animals / Spike Growth concentration."
    },
}


def render_shell(title: str, desc: str, canonical: str, body_html: str, schema_json: str = "") -> str:
    schema_tag = f'<script type="application/ld+json">{schema_json}</script>' if schema_json else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{canonical}" />
  <link rel="stylesheet" href="/assets/style.css" />
  {schema_tag}
</head>
<body>
  <header class="site-header">
    <div class="wrap nav-row">
      <a class="brand" href="/"><span>D&amp;D</span>PointBuy.com</a>
      <nav class="nav-links" aria-label="Main navigation">
        <a href="/">Calculator</a>
        <a href="/rules/2024-point-buy/">2024 Rules</a>
        <a href="/guides/point-buy-vs-standard-array/">vs Standard Array</a>
        <a href="/guides/point-buy-chart/">Cost Chart</a>
        <a href="/#class-builds">Class Builds</a>
      </nav>
    </div>
  </header>
  <main class="wrap">
    {body_html}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <p><strong>dndpointbuy.com</strong> — Independent D&amp;D 5e &amp; 2024 character ability score utility. | <a href="/">Calculator</a> | <a href="/about/">About</a> | <a href="/privacy/">Privacy</a> | <a href="/contact/">Contact</a> | <a href="/sitemap.xml">Sitemap</a> | <a href="/llms.txt">llms.txt</a></p>
    </div>
  </footer>
</body>
</html>"""


def write_page(rel_path: str, html: str):
    out = os.path.join(SITE_DIR, rel_path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)


def build_all():
    urls = [f"{DOMAIN}/"]

    # 1. Core Guides
    rules_2024 = """
    <section class="hero">
      <h1>D&amp;D 2024 Point Buy Rules (5.5e PHB Changes Explained)</h1>
      <p>Everything that stayed the same—and the one big change to Ability Score Increases—in the 2024 Player's Handbook.</p>
    </section>
    <article class="card">
      <h2>What Changed in D&amp;D 2024 Point Buy?</h2>
      <ul>
        <li><strong>Same 27-Point Budget:</strong> You still start with all six abilities at 8 and spend 27 points up to a base maximum of 15.</li>
        <li><strong>Same Cost Table:</strong> 8 (0), 9 (1), 10 (2), 11 (3), 12 (4), 13 (5), 14 (7), 15 (9).</li>
        <li><strong>Background ASI (New):</strong> Your +2/+1 (or +1/+1/+1) bonuses now come from your <strong>Background</strong> rather than your Species.</li>
        <li><strong>Level 1 Max Score:</strong> 17 (15 base + 2 Background bonus), capped at 20 later via Feats/ASIs.</li>
      </ul>
      <p><a class="btn btn-primary" href="/?mode=2024">Launch D&amp;D 2024 Point Buy Calculator &rarr;</a></p>
    </article>
    """
    write_page("/rules/2024-point-buy/index.html", render_shell(
        "D&D 2024 Point Buy Rules (5.5e PHB Guide) — dndpointbuy.com",
        "Complete guide to D&D 2024 Point Buy rules: 27-point budget, 8–15 cost table, and Background +2/+1 Ability Score Increases.",
        f"{DOMAIN}/rules/2024-point-buy/",
        rules_2024,
    ))
    urls.append(f"{DOMAIN}/rules/2024-point-buy/")

    vs_std = """
    <section class="hero">
      <h1>Point Buy vs Standard Array (D&amp;D 5e &amp; 2024 Comparison)</h1>
      <p>Both use 27 points—here is when Point Buy beats Standard Array and when Standard Array is faster.</p>
    </section>
    <article class="card">
      <h2>Side-by-Side Comparison</h2>
      <table class="ref-table">
        <thead><tr><th>Feature</th><th>27-Point Buy</th><th>Standard Array (15,14,13,12,10,8)</th></tr></thead>
        <tbody>
          <tr><td>Total Point Value</td><td>27 points</td><td>27 points (9+7+5+4+2+0)</td></tr>
          <tr><td>Best for SAD Classes (Wizard, Rogue)</td><td>15/14/14/12/8/8 (stronger CON/DEX)</td><td>15/14/13/12/10/8 (1 odd secondary)</td></tr>
          <tr><td>Best for MAD Classes (Paladin, Monk)</td><td>15/15/15/8/8/8 or 15/15/14/10/8/8</td><td>15/14/13 (lower secondary stats)</td></tr>
          <tr><td>Speed at Table</td><td>1–2 minutes</td><td>30 seconds</td></tr>
        </tbody>
      </table>
      <p style="margin-top:16px;"><a class="btn btn-primary" href="/?str=15&dex=14&con=13&int=12&wis=10&cha=8">Load Standard Array in Calculator &rarr;</a></p>
    </article>
    """
    write_page("/guides/point-buy-vs-standard-array/index.html", render_shell(
        "Point Buy vs Standard Array (D&D 5e & 2024) — dndpointbuy.com",
        "Compare D&D 5e & 2024 Point Buy vs Standard Array (15, 14, 13, 12, 10, 8) with exact point math and class recommendations.",
        f"{DOMAIN}/guides/point-buy-vs-standard-array/",
        vs_std,
    ))
    urls.append(f"{DOMAIN}/guides/point-buy-vs-standard-array/")

    chart_html = """
    <section class="hero">
      <h1>D&amp;D 5e &amp; 2024 Point Buy Cost Chart (8 to 15)</h1>
      <p>Quick-reference ability score cost table and most common legal 27-point spreads.</p>
    </section>
    <article class="card">
      <h2>Ability Score Point Costs</h2>
      <table class="ref-table">
        <thead><tr><th>Score</th><th>Cost</th><th>Step Cost</th><th>Modifier</th></tr></thead>
        <tbody>
          <tr><td>8</td><td>0</td><td>—</td><td>-1</td></tr>
          <tr><td>9</td><td>1</td><td>+1</td><td>-1</td></tr>
          <tr><td>10</td><td>2</td><td>+1</td><td>+0</td></tr>
          <tr><td>11</td><td>3</td><td>+1</td><td>+0</td></tr>
          <tr><td>12</td><td>4</td><td>+1</td><td>+1</td></tr>
          <tr><td>13</td><td>5</td><td>+1</td><td>+1</td></tr>
          <tr><td>14</td><td>7</td><td>+2</td><td>+2</td></tr>
          <tr><td>15</td><td>9</td><td>+2</td><td>+2</td></tr>
        </tbody>
      </table>
      <h3>Popular Legal 27-Point Spreads</h3>
      <ul>
        <li><strong>15 / 15 / 15 / 8 / 8 / 8</strong> (9+9+9 = 27) — Min-Max MAD build</li>
        <li><strong>15 / 15 / 14 / 10 / 8 / 8</strong> (9+9+7+2 = 27) — Balanced MAD build</li>
        <li><strong>15 / 14 / 14 / 12 / 8 / 8</strong> (9+7+7+4 = 27) — Optimal Caster/SAD build</li>
        <li><strong>15 / 14 / 13 / 12 / 10 / 8</strong> (9+7+5+4+2+0 = 27) — Standard Array</li>
      </ul>
      <p><a class="btn btn-primary" href="/">Open Interactive Calculator &rarr;</a></p>
    </article>
    """
    write_page("/guides/point-buy-chart/index.html", render_shell(
        "D&D 5e Point Buy Cost Chart (8–15 Table & Best Spreads) — dndpointbuy.com",
        "Official D&D 5e & 2024 Point Buy cost chart from 8 to 15, plus the best legal 27-point ability score spreads.",
        f"{DOMAIN}/guides/point-buy-chart/",
        chart_html,
    ))
    urls.append(f"{DOMAIN}/guides/point-buy-chart/")

    # 2. 12 Class Build Pages (with Phase 1 sibling cross-link mesh)
    all_class_chips = "".join(
        f'<a class="chip" href="/builds/{c}/">{c.title()}</a>' for c in CLASS_DATA
    )
    for cls, info in CLASS_DATA.items():
        p = info["preset"]
        q = "&".join(f"{k}={v}" for k, v in p.items())
        deep_link = f"/?mode=2024&{q}"
        rows = ""
        for stat in ("str", "dex", "con", "int", "wis", "cha"):
            base = p[stat]
            bon = p.get("b" + stat, 0)
            tot = base + bon
            m = (tot - 10) // 2
            ms = f"+{m}" if m >= 0 else str(m)
            rows += f"<tr><td><strong>{stat.upper()}</strong></td><td>{base}</td><td>+{bon}</td><td><strong>{tot}</strong></td><td>{ms}</td><td>{COST_TABLE[base]} pts</td></tr>"

        body = f"""
        <section class="hero">
          <h1>{info['h1']}</h1>
          <p>Primary Priorities: <strong>{info['primary']}</strong> | Recommended ASI: <strong>{info['asi']}</strong></p>
        </section>
        <article class="card">
          <h2>Recommended 27-Point Array</h2>
          <table class="ref-table">
            <thead><tr><th>Stat</th><th>Base</th><th>ASI</th><th>Total</th><th>Mod</th><th>Cost</th></tr></thead>
            <tbody>{rows}</tbody>
          </table>
          <p style="margin-top:16px;"><a class="btn btn-primary" href="{deep_link}">Load This {cls.title()} Build in Calculator &rarr;</a></p>
        </article>
        <div class="grid-2">
          <article class="card">
            <h3>Why This Spread Works</h3>
            <p>{info['why']}</p>
            <p>In both the 2014 5e rules and the 2024 Player's Handbook, keeping your primary ability at 17 at Level 1 sets up an immediate +1 half-feat at Level 4 to reach 18 (+4 modifier) without falling behind on feat progression.</p>
          </article>
          <article class="card">
            <h3>Alternative Variant &amp; Level 4–8 Plan</h3>
            <p>{info['alt']}</p>
            <p>At Level 4, prioritize a +1 half-feat in your primary stat, then push your primary score to 20 at Level 8 or take War Caster / Resilient (CON) if you concentrate on key spells. Compare this against the <a href="/guides/point-buy-vs-standard-array/">Standard Array (15/14/13/12/10/8)</a> or inspect the <a href="/guides/point-buy-chart/">8–15 Cost Chart</a>.</p>
          </article>
        </div>
        <article class="card">
          <h3>Explore Other 2024 Class Point Buy Builds</h3>
          <div class="build-chips">{all_class_chips}</div>
        </article>
        <article class="card">
          <h3>Ruleset &amp; Editorial Verification</h3>
          <p><strong>Sources:</strong> D&amp;D 5e System Reference Document (SRD 5.1) &amp; 2024 Player's Handbook Origin ASI rules (+2/+1 or +1/+1/+1). <strong>Last Updated:</strong> November 28, 2026.</p>
        </article>
        """
        short_title = f"{cls.title()} Point Buy 5e & 2024 — dndpointbuy.com"
        write_page(f"/builds/{cls}/index.html", render_shell(
            short_title,
            f"Best {cls.title()} Point Buy 5e & 2024 ability score array ({info['asi']}). Load directly into our free 27-point calculator.",
            f"{DOMAIN}/builds/{cls}/",
            body,
        ))
        urls.append(f"{DOMAIN}/builds/{cls}/")

    # 2b. /builds/ Hub + Trust & Policy Pages
    builds_hub_body = f"<section class='hero'><h1>All 12 D&amp;D 5e &amp; 2024 Class Point Buy Builds</h1><p>Compare optimal 27-point starting arrays across all 12 core classes.</p></section><article class='card'><h2>Select Your Class</h2><div class='build-chips'>{all_class_chips}</div></article>"
    write_page("/builds/index.html", render_shell("All 12 D&D Class Point Buy Builds — dndpointbuy.com", "Optimal 27-point buy builds for all 12 D&D 5e & 2024 classes.", f"{DOMAIN}/builds/", builds_hub_body))
    urls.append(f"{DOMAIN}/builds/")

    trust_pages = [
        ("/about/", "About Us — dndpointbuy.com", "About dndpointbuy.com",
         "<article class='card'><h2>Methodology &amp; Ruleset Accuracy</h2><p>dndpointbuy.com is an independent tabletop RPG utility built for D&amp;D 5e (2014) and D&amp;D 2024 players and Dungeon Masters. Every calculation follows the official 27-point budget, 8–15 base score cost table, and 2024 Background Origin ASI rules (+2/+1 or +1/+1/+1). Not affiliated with Wizards of the Coast.</p></article>"),
        ("/privacy/", "Privacy Policy — dndpointbuy.com", "Privacy Policy",
         "<article class='card'><h2>Zero-Tracking Client-Side Calculator</h2><p>All ability score calculations run locally in your browser. We do not require accounts or store character sheets on our servers. Shareable build URLs encode stats in query parameters only. Standard server access logs and third-party analytics/ad partners (such as Google Analytics or AdSense/Adsterra, if enabled) may use cookies subject to your browser settings.</p></article>"),
        ("/contact/", "Contact Us — dndpointbuy.com", "Contact dndpointbuy.com",
         "<article class='card'><h2>Feedback &amp; Corrections</h2><p>Spotted a ruleset edge case or want to suggest a new class preset? Reach us via our open-source repository at <a href='https://github.com/mesalex/dndpointbuy'>github.com/mesalex/dndpointbuy</a> or email <strong>hello@dndpointbuy.com</strong>.</p></article>"),
    ]
    for path, t, h1, b in trust_pages:
        write_page(f"{path}index.html", render_shell(t, f"{h1} — dndpointbuy.com", f"{DOMAIN}{path}", f"<section class='hero'><h1>{h1}</h1></section>{b}"))
        urls.append(f"{DOMAIN}{path}")

    # 3. sitemap.xml + robots.txt + llms.txt
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sm_items = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if u == DOMAIN + '/' else '0.8'}</priority></url>"
        for u in urls
    )
    write_page("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_items}\n</urlset>\n')
    write_page("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

    llms_lines = [
        "# dndpointbuy.com",
        "> Free, zero-bloat D&D 5e & 2024 27-Point Buy Calculator with Background/Racial ASI, 12 class presets, and shareable build links.",
        "",
        "## Core Tools & Guides",
        f"- [D&D Point Buy Calculator]({DOMAIN}/): Interactive 27-point buy tool (5e & 2024 rules, 8–15 cost table, shareable URLs).",
        f"- [D&D 2024 Point Buy Rules]({DOMAIN}/rules/2024-point-buy/): 2024 PHB Background ASI rules explained.",
        f"- [Point Buy vs Standard Array]({DOMAIN}/guides/point-buy-vs-standard-array/): Math and class comparison.",
        f"- [Point Buy Cost Chart]({DOMAIN}/guides/point-buy-chart/): 8–15 point costs and top legal spreads.",
        "",
        "## Class Build Guides",
    ]
    for cls, info in CLASS_DATA.items():
        llms_lines.append(f"- [{cls.title()} Point Buy]({DOMAIN}/builds/{cls}/): {info['asi']}")
    write_page("/llms.txt", "\n".join(llms_lines) + "\n")

    print(f"BUILT {len(urls)} pages + sitemap.xml + robots.txt + llms.txt in {SITE_DIR}")


if __name__ == "__main__":
    build_all()
