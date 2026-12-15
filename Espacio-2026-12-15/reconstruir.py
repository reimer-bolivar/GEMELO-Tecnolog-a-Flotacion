from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
files={'tecnología Flotación/Lago de datos/10 Infografías/INF-FL-CATALOGO-VISUAL-R00.zip': '4965ac96f0e4ccf2915e659c218d997824a7b4be955d4135c2e8db440b3c6275', 'tecnología Flotación/Lago de datos/19 Ebook maestro integral/01 Ebook/EBOOK-FL-INTEGRAL-001-R00.pdf': '61053da12c446deae7818c51c9ea16d8299c9fbe579304db7192a4e830ea1cf7', 'tecnología Flotación/Lago de datos/19 Ebook maestro integral/03 Paquete editable/EBOOK-FL-INTEGRAL-001-R00-editable.zip': '574bf281e21c486001ab931a7d1ede1d59757c0727d33c2b20f4c61a5dcb7017', 'tecnología Flotación/Lago de datos/19 Ebook maestro integral/EBOOK-FL-INTEGRAL-001-R00-editable.zip': '574bf281e21c486001ab931a7d1ede1d59757c0727d33c2b20f4c61a5dcb7017', 'tecnología Flotación/Lago de datos/19 Ebook maestro integral/EBOOK-FL-INTEGRAL-001-R00.pdf': '61053da12c446deae7818c51c9ea16d8299c9fbe579304db7192a4e830ea1cf7'}
for name,digest in files.items():
    p=root/name
    data=b"".join(q.read_bytes() for q in sorted(p.parent.glob(p.name+".[0-9][0-9][0-9]")))
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError("Partes incompletas o dañadas en "+name)
    if not p.exists():
        with p.open("xb") as out:
            out.write(data)
    if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
        raise ValueError("Ya existe otro archivo con el nombre "+name)
    print("Verificado",name)
