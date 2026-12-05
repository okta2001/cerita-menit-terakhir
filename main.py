#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — "Satu Menit Terakhir".

Writes one complete short story to the harness output file: an old
clockmaker who steals one minute from every clock he repairs, saving
them in a glowing jar to buy his dying wife more time. The story is a
fixed constant, so every run produces byte-identical output that the
sealed gate can measure (UTF-8, 1-1000 characters).
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The story: a complete arc in under 1000 characters — a theft, a
# death one minute too soon, the jar smashed open, the stolen minutes
# flying home to do small good all over town, and one minute coming
# back to the bedside clock so she can wake, smile, and say the line
# the whole story was built to earn.
STORY = (
    "Pak Wiryo, tukang jam berusia 81 tahun, mencuri satu menit dari "
    "setiap jam yang ia perbaiki. Menit-menit itu bersinar seperti "
    "kunang-kunang di dalam toples kaca di samping ranjang istrinya, "
    "Sari, yang sekarat. “Sedikit lagi penuh,” bisiknya tiap malam, "
    "“dan kau kuberi waktu ekstra untuk tinggal.” Pada malam keenam "
    "puluh, Sari berhenti bernapas — satu menit sebelum toplesnya "
    "penuh. Dengan tangan gemetar, Pak Wiryo membanting toples itu ke "
    "lantai. Enam puluh menit cahaya beterbangan keluar jendela, "
    "pulang ke jam-jam di seluruh kota: seorang sopir mengerem tepat "
    "sebelum menabrak bocah penyeberang; seorang ibu sempat berlari "
    "memeluk anaknya di gerbang sekolah; seorang ayah tiba di rumah sebelum putrinya "
    "tertidur. Lalu jam kecil di samping ranjang berdentang satu "
    "kali. Sari membuka mata dan tersenyum. “Akhirnya,” katanya, "
    "“kau tepat waktu.” Pak Wiryo menggenggam tangannya. Untuk "
    "pertama kalinya, ia tidak mencuri apa pun. Ia hanya tinggal."
)


def main() -> None:
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    main()
