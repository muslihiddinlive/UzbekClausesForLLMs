# HOLAT (01.01.2027). Yangi suhbatda avval shuni o'qing

## Qayerda qoldik
`data/data.jsonl` tayyor: 576 misol. Manbalari: `data.txt` (155) va `tozalangan.txt`.
Qayta yasash:

    cd data
    python ../tools/ismlar.py data.txt tozalangan.txt
    python ../tools/konvertor.py ismli.txt

## Keyin
1. `data.jsonl`ni Qwen tokenizer'ining chat template'i bilan sinash (hali sinalmagan).
2. Kaggle'da LoRA (boshlang'ich: Qwen3.5-4B, HF safetensors) -> merge -> GGUF -> Ollama.
3. Egasi o'qitishga qo'shilmaydigan 40 ta sinov gapi yozadi.
4. `tools/sinov.html`: model nomi, asbob nomlari va namuna o'qilishini tuzatish.
5. Alifbo haqidagi javobga yangi alifbo (2027-yil 22-aprel) qo'shilsin.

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
