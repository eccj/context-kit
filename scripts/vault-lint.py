#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vault-lint.py — sıfır dış-bağımlılık (python3 stdlib) vault linter.

Kullanım:
    python3 vault-lint.py [<vault-yolu>]

Varsayılan vault-yolu: ./example-vault (betiğin çalıştırıldığı dizine göre
göreli). Kişisel bir yol varsayılan DEĞİLDİR — kendi kasanız için argüman
olarak yol verin: `python3 vault-lint.py /path/to/your-vault`.

Vault yapısı beklentisi: raw/ + entities/ + concepts/ + INDEX.md + RULES.md
Sayfalar: entities/*.md ve concepts/*.md

Frontmatter alan-adları (geriye-uyumlu, ikisi de kabul edilir):
    source: / kaynak:            — kaynağın nereden geldiği (raw/ yolu veya orijinal yol)
    valid_until: / gecerlilik:    — YYYY-MM-DD geçerlilik tarihi
Yeni vault'lar için İngilizce (source:/valid_until:) önerilir; eski
(kaynak:/gecerlilik:) yalnız geriye-uyumluluk için tanınır.

Çıkış kodu:
    1  — ölü-link VEYA frontmatter-eksik varsa
    0  — aksi halde (yetim-sayfa ve süresi-geçmiş yalnız İHBAR, exit'i etkilemez)
"""

import sys
import os
import re
import subprocess
import datetime

LINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


def eprint(*a, **kw):
    print(*a, **kw)


def load_pages(vault):
    """entities/*.md ve concepts/*.md sayfalarını yükler.

    Döner: dict adı -> {"path":..., "kategori": "entities"|"concepts",
                          "text":..., "frontmatter": str|None}
    """
    pages = {}
    for kategori in ("entities", "concepts"):
        d = os.path.join(vault, kategori)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".md"):
                continue
            path = os.path.join(d, fn)
            if not os.path.isfile(path):
                continue
            name = fn[: -len(".md")]
            try:
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
            except UnicodeDecodeError as e:
                text = ""
                eprint(f"UYARI: {path} utf-8 ile okunamadı ({e}) — boş sayım.")
            m = FRONTMATTER_RE.match(text)
            frontmatter = m.group(1) if m else None
            if name in pages:
                eprint(f"UYARI: çakışan sayfa adı '{name}' ({kategori}) — önceki kayıt eziliyor.")
            pages[name] = {
                "path": path,
                "kategori": kategori,
                "text": text,
                "frontmatter": frontmatter,
            }
    return pages


def extract_links(text):
    """[[hedef]] linklerini çıkarır; pipe/# öncesi kısmı alır, strip eder."""
    out = []
    for raw in LINK_RE.findall(text):
        target = raw.split("|", 1)[0]
        target = target.split("#", 1)[0]
        target = target.strip()
        if target:
            out.append(target)
    return out


def check_dead_links(pages, known_targets):
    dead = []  # (sayfa, hedef)
    for name, info in sorted(pages.items()):
        for target in extract_links(info["text"]):
            if target not in known_targets:
                dead.append((name, target))
    return dead


def check_orphans(pages):
    """INDEX.md sayılmaz — yalnız entities/concepts içeriğindeki gerçek linkler."""
    incoming = {name: 0 for name in pages}
    for name, info in pages.items():
        for target in extract_links(info["text"]):
            if target == name:
                continue  # kendine link, gelen-link sayılmaz
            if target in incoming:
                incoming[target] += 1
    orphans = sorted(n for n, c in incoming.items() if c == 0)
    return orphans, incoming


def check_frontmatter(pages):
    """kaynak/gecerlilik (legacy) VEYA source/valid_until (yeni) — ikisi de kabul edilir."""
    missing = []  # (sayfa, eksik-alanlar)
    for name, info in sorted(pages.items()):
        eksik = []
        fm = info["frontmatter"]
        if fm is None:
            eksik = ["source/kaynak", "valid_until/gecerlilik"]
        else:
            if not (re.search(r"(?m)^source:\s*\S", fm) or re.search(r"(?m)^kaynak:\s*\S", fm)):
                eksik.append("source/kaynak")
            if not (re.search(r"(?m)^valid_until:\s*\S", fm) or re.search(r"(?m)^gecerlilik:\s*\S", fm)):
                eksik.append("valid_until/gecerlilik")
        if eksik:
            missing.append((name, eksik))
    return missing


def check_expired(pages, today):
    """valid_until: (yeni) veya gecerlilik: (legacy) alanını okur."""
    expired = []  # (sayfa, tarih)
    bad_date = []  # (sayfa, ham-deger)
    for name, info in sorted(pages.items()):
        fm = info["frontmatter"]
        if not fm:
            continue
        m = re.search(r"(?m)^valid_until:\s*(\S+)", fm) or re.search(r"(?m)^gecerlilik:\s*(\S+)", fm)
        if not m:
            continue
        raw = m.group(1)
        try:
            y, mo, d = (int(x) for x in raw.split("-"))
            dt = datetime.date(y, mo, d)
        except (ValueError, TypeError):
            bad_date.append((name, raw))
            continue
        if dt < today:
            expired.append((name, raw))
    return expired, bad_date


def graf_nabzi(pages):
    per_page = {}
    for name, info in pages.items():
        per_page[name] = len(extract_links(info["text"]))
    toplam = sum(per_page.values())
    n = len(pages)
    ort = round(toplam / n, 2) if n else 0.0
    entities_toplam = sum(c for n_, c in per_page.items() if pages[n_]["kategori"] == "entities")
    concepts_toplam = sum(c for n_, c in per_page.items() if pages[n_]["kategori"] == "concepts")
    en_az = sorted(per_page.items(), key=lambda kv: (kv[1], kv[0]))[:3]
    return {
        "toplam": toplam,
        "ortalama": ort,
        "entities_toplam": entities_toplam,
        "concepts_toplam": concepts_toplam,
        "en_az_linkli": en_az,
        "sayfa_sayisi": n,
    }


def check_raw_integrity(vault):
    raw_dir = os.path.join(vault, "raw")
    git_dir = os.path.join(vault, ".git")
    if not os.path.isdir(git_dir):
        return "atla", "git deposu yok (.git bulunamadı) — kontrol atlandı."
    if not os.path.isdir(raw_dir):
        return "atla", "raw/ dizini yok — kontrol atlandı."
    try:
        res = subprocess.run(
            ["git", "-C", vault, "diff", "--name-only", "HEAD", "--", "raw/"],
            capture_output=True, text=True, timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as e:
        return "atla", f"git komutu çalıştırılamadı ({e}) — kontrol atlandı."
    if res.returncode != 0:
        return "atla", f"git diff hata verdi (rc={res.returncode}): {res.stderr.strip()} — kontrol atlandı."
    changed = [l for l in res.stdout.splitlines() if l.strip()]
    if changed:
        return "ihlal", changed
    return "temiz", []


def main():
    vault = sys.argv[1] if len(sys.argv) > 1 else "./example-vault"
    vault = os.path.abspath(os.path.expanduser(vault))

    lines = []
    lines.append("=== VAULT-LINT RAPORU ===")
    lines.append(f"Vault: {vault}")

    if not os.path.isdir(vault):
        lines.append(f"HATA: vault dizini bulunamadı: {vault}")
        print("\n".join(lines))
        sys.exit(1)

    pages = load_pages(vault)
    n_entities = sum(1 for p in pages.values() if p["kategori"] == "entities")
    n_concepts = sum(1 for p in pages.values() if p["kategori"] == "concepts")
    lines.append(f"Sayfa sayısı: {len(pages)} (entities={n_entities}, concepts={n_concepts})")
    lines.append("")

    known_targets = set(pages.keys()) | {os.path.splitext(f)[0] for f in os.listdir(vault) if f.endswith(".md")}  # kök-seviye sistem-dosyaları (RULES/INDEX/GUARDRAILS/...) geçerli hedeftir

    exit_code = 0

    # 1. ÖLÜ-LINK
    dead = check_dead_links(pages, known_targets)
    lines.append(f"[1] ÖLÜ-LINK — {len(dead)} adet")
    if dead:
        exit_code = 1
        for sayfa, hedef in dead:
            lines.append(f"    HATA: {sayfa}.md -> [[{hedef}]] hedefi yok")
    else:
        lines.append("    Yok — tüm [[link]] hedefleri mevcut.")
    lines.append("")

    # 2. YETİM-SAYFA (İHBAR)
    orphans, incoming = check_orphans(pages)
    lines.append(f"[2] YETİM-SAYFA (İHBAR) — {len(orphans)} adet")
    if orphans:
        for name in orphans:
            lines.append(f"    İHBAR: {name}.md — hiçbir sayfadan gelen-link yok (INDEX hariç)")
    else:
        lines.append("    Yok — her sayfa en az bir sayfadan içerik-linki alıyor.")
    lines.append("")

    # 3. FRONTMATTER
    missing_fm = check_frontmatter(pages)
    lines.append(f"[3] FRONTMATTER — eksik: {len(missing_fm)} sayfa")
    if missing_fm:
        exit_code = 1
        for name, eksik in missing_fm:
            lines.append(f"    HATA: {name}.md — eksik alan(lar): {', '.join(eksik)}")
    else:
        lines.append("    Tam — tüm sayfalarda source/kaynak: ve valid_until/gecerlilik: var.")
    lines.append("")

    # 4. SÜRESİ-GEÇMİŞ (İHBAR)
    today = datetime.date.today()
    expired, bad_date = check_expired(pages, today)
    lines.append(f"[4] SÜRESİ-GEÇMİŞ (İHBAR, bugün={today.isoformat()}) — {len(expired)} adet")
    if expired:
        for name, raw in expired:
            lines.append(f"    İHBAR: {name}.md — valid_until/gecerlilik: {raw} < {today.isoformat()}")
    else:
        lines.append("    Yok — süresi geçmiş sayfa yok.")
    if bad_date:
        for name, raw in bad_date:
            lines.append(f"    UYARI: {name}.md — geçerlilik tarihi ayrıştırılamadı: '{raw}'")
    lines.append("")

    # 5. GRAF-NABZI
    gn = graf_nabzi(pages)
    lines.append("[5] GRAF-NABZI")
    lines.append(f"    Toplam [[link]]: {gn['toplam']}")
    lines.append(f"    Sayfa-başına-ortalama: {gn['ortalama']:.2f}")
    lines.append(f"    Kırılım: entities={gn['entities_toplam']} · concepts={gn['concepts_toplam']}")
    lines.append("    En-az-linkli 3 sayfa (çıkış-linki sayısına göre):")
    for name, c in gn["en_az_linkli"]:
        lines.append(f"      - {name}.md: {c} link")
    lines.append("")

    # 6. RAW-BÜTÜNLÜĞÜ
    raw_status, raw_detail = check_raw_integrity(vault)
    lines.append("[6] RAW-BÜTÜNLÜĞÜ")
    if raw_status == "atla":
        lines.append(f"    ATLANDI: {raw_detail}")
    elif raw_status == "temiz":
        lines.append("    Temiz — raw/ altında git-diff yok (HEAD'e göre).")
    else:
        lines.append(f"    İHLAL: raw/ altında {len(raw_detail)} değişmiş dosya (raw/ değişmez olmalı):")
        for f in raw_detail:
            lines.append(f"      - {f}")
        # raw bütünlüğü ihlali görev tanımında exit-koduna dahil değil (yalnız ölü-link/frontmatter);
        # yine de rapor bunu net şekilde İHLAL olarak işaretler.
    lines.append("")

    lines.append(f"SONUÇ: EXIT={exit_code}")
    print("\n".join(lines))
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
