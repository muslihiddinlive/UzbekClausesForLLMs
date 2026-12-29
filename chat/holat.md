# HOLAT (oxirgi yangilanish: 29.12.2026). Yangi suhbatda avval shuni o'qing

## Qayerda qoldik
Egasi `data.txt` ga birinchi 20 ta misolni yozishni boshlayapti (10 oddiy savol, 5 asbob, 5 ruxsat).
Hali bitta ham misol tekshirilmagan.

## Keyingi qadamlar
1. 20 misol -> Claude faqat xatolarini ko'rsatadi -> `data.jsonl` (skript `suhbat.md` da).
2. 300 taga yetkazish: 100 oddiy, 100 asbob, 50 ruxsat, 30 kasb, 20 "bilmayman".
3. Kaggle'da LoRA -> merge -> GGUF -> `ollama create`. (Akkaunt hali tekshirilmagan.)
4. Keyin: ovoz, ulanishlar, Windows -> Linux -> Android.

## Maqsad
O'zbekcha ravon, tool calling'da kuchli, qisqa va forward-thinker ochiq agent.
Abliterated asos; o'chirish/yuborishdan oldin ruxsat so'raydi (ilova kodida ham majburiy).
Batafsil: `gaplar/001-talablar.md`.

## Muhit
Windows 11, 16 GB, Iris Xe. Ollama 0.40.26, `huihui_ai/qwen3.5-abliterated:4b`, Claude Code 2.1.358.
Hal qilinmagan: Claude Code'da "API error, retrying". `ollama run` ishlaydi, sekin.

## Test
delete_file to'g'ri | Telegram: ism "Aliga" bo'lib ketdi | o'zbekcha matn yomon.

## Qoidalar
- Javoblar o'zbekcha, qisqa, amaliy.
- O'qitish misollarini egasi yozadi; Claude javoblari dataset emas.
- "Push qil" = yangi gaplar `gaplar/` ga, holat shu faylga.
- Litsenziya hozircha yo'q. Token faylga yozilmaydi; ish tugagach egasi revoke qiladi.
