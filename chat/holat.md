# HOLAT (30.12.2026). Yangi suhbatda avval shuni o'qing

## Qayerda qoldik
`data/data.txt`: 155 / 300 misol. Qolgan 145 tasi uchun DeepSeek prompti berilgan:
55 fayl o'chirish (yangi nom va tuzilish), 50 yangi savol, 25 aniqlashtirish, 15 kasb (avval savol), 50 tadan.

## Keyin
300 misol -> Kaggle'da LoRA (boshlang'ich: Qwen3.5-4B, HF safetensors; 9B xotiraga tor) -> merge -> GGUF -> Ollama.

## Muhit
Windows 11, 16 GB, Iris Xe. Ollama; o'rnatilgan `huihui_ai/qwen3.5-abliterated:9b` (4b o'chirilgan), sekin.
`setx OLLAMA_CONTEXT_LENGTH 8192` tavsiya qilingan. PowerShell'da `Gate` ruxsat funksiyasi sinalgan.

## 9B sinovi
Oddiy savol: yaxshi. Asbob tanlash: to'g'ri. Ism: "Aliga" (kerak "Ali").
Bir marta asbob chaqirmay matnda so'radi. Tizim ko'rsatmasisiz savolga send_message chaqirgan (4b/9b beqaror).

## Eslatmalar
- O'qitish skriptida rad etish misollari asbob natijasi (tool: rad etildi) formatiga o'girilsin.
- Qo'shimcha kesish kodda: avval ism kontaktdan o'zicha qidirilsin.
- Public qilishdan oldin: shaxsiy ma'lumot va token yo'qligi tekshirilsin.
- Claude javoblari dataset emas; Claude faqat format va xatolarni tuzatadi.
- Litsenziya hozircha yo'q.
