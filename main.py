from pathlib import Path

ENTRY = """Ayam Taliwang Lombok (2 porsi)
Bahan: 1 ekor ayam kampung muda 700 g, belah dada tanpa putus; 2 sdm minyak; 1 sdt garam; 1 sdt gula merah; 1 sdt terasi bakar; 150 ml air; 1 jeruk limau.
Bumbu halus: 8 cabai merah keriting, 6 cabai rawit, 6 bawang merah, 4 bawang putih, 2 tomat, 3 kemiri sangrai, 1 ruas kencur.
1) Lumuri ayam dengan garam dan jeruk limau 15 menit. Bakar atau oven 200°C selama 20 menit sampai kulit kering dan lemak menetes.
2) Tumis bumbu halus dan terasi dengan minyak, api sedang, 6-8 menit sampai merah gelap, harum, dan minyak naik. Masukkan gula merah, sisa garam, dan air; masak 3 menit.
3) Oles ayam dengan separuh sambal, bakar 5 menit per sisi sambil dioles lagi sampai tepinya gosong tipis dan daging matang.
Sajikan panas dengan plecing kangkung dan nasi: pedasnya nendang, kulitnya smoky, sambalnya nempel sampai ke tulang."""


def revised_entry() -> str:
    # Revision (pass 2): normalize line endings before the length gate.
    text = ENTRY.replace("\r\n", "\n").strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1..1000")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(revised_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
