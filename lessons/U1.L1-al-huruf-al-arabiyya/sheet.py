"""story/tutto.jpg: the story, the painted elements and one real frame for every place, beside a frame of the intro"""
import glob, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
C = ["1. Fiume di notte: la penna e la domanda aperta", "2. Due conteggi: 29 pronunciate, 28 scritte", "3. La goccia d'oro mette i punti", "4. Lo scaffale con le 29 lettere", "5. La hamza (prima) e l'alif (penultima)", "6. L'alif: sempre ferma, dopo una fatha", "7. Ferma, oppure con fatha, damma, kasra", "8. La shadda: due lettere in una", "9. Al-Husary: tutta la lezione in un versetto", "10. L'ordine abjad: quattro parole comuni", "11. La strada si divide: Oriente e Occidente", "12. Quiz 1, sulla regola", "13. Quiz 2, caso nuovo da guardare", "14. Quiz 3, caso nuovo da ascoltare", "15. Alba: riassunto e saluto"]
A = [("INTRO del corso (per confronto)", "../U0.L0-intro/story/09.jpg")] + [(c, glob.glob(f"story/{i + 1}-*.jpg")[0]) for i, c in enumerate(C)]
w, h, g, b = 640, 360, 16, 40; ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21); o = Image.new("RGB", (4 * w + 5 * g, 4 * (h + b + g) + g + 330), (9, 33, 30)); d = ImageDraw.Draw(o)
for i, (c, f) in enumerate(A): x, y = g + i % 4 * (w + g), g + i // 4 * (h + b + g); o.paste(Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS), (x, y)); i or d.rectangle((x, y, x + w - 1, y + h - 1), outline=(240, 192, 96), width=4); d.text((x + 4, y + h + 7), c, font=ft, fill=(240, 192, 96) if not i else (246, 235, 203))
y = 4 * (h + b + g) + g; d.text((g + 4, y), "Elementi dipinti: penna, canna, calamaio, goccia, rotoli per le risposte, lampade, tavolette", font=ft, fill=(246, 235, 203))
for i, n in enumerate(("l6pen", "l6plate", "l6post", "l6tile")): a = Image.open(f"../engine/img/{n}.png").convert("RGBA"); a.thumbnail((w, 280)); o.paste(a, (g + i * (w + g) + (w - a.width) // 2, y + 36), a)
o.save("story/tutto.jpg", quality=90)
