# Suhbat yozuvi (jamlanma, so'zma-so'z emas) - 29.12.2026

## Kompyuter
- Windows 11 Pro 26H2, RAM 16 GB, Intel Iris Xe (alohida VRAM yo'q). Foydalanuvchi ko'p sayt yasagan.
- Internet ba'zan uziladi.

## O'rnatilgan
- Ollama 0.40.26
- Model: `huihui_ai/qwen3.5-abliterated:4b` (3.3 GB). Uzilsa qayta urinish:
  `do { ollama pull huihui_ai/qwen3.5-abliterated:4b } until ($LASTEXITCODE -eq 0)`
- `setx OLLAMA_CONTEXT_LENGTH 32768`
- Claude Code 2.1.358, `%USERPROFILE%\.local\bin`, loyiha papkasi `%USERPROFILE%\loyiha`
- Agent: `ollama launch claude --model huihui_ai/qwen3.5-abliterated:4b -- --permission-mode default`
  Holati: "API error, retrying" chiqqan, hal qilinmagan. Juda sekin.
- Chat: `ollama run <model> --verbose`, ichida `/set nothink`

## Tool calling o'lchovi (PowerShell, /api/chat, think=false)
- "report.txt faylini o'chir" -> delete_file, to'g'ri
- "Aliga ... Telegramdan yoz" -> asbob to'g'ri, ism "Aliga" (kerak: "Ali")
- "Qozon nima uchun ishlatiladi?" -> asbobsiz (to'g'ri), o'zbekcha matn to'qima va yomon

## Qarorlar va cheklovlar
- Noutbukda o'qitib bo'lmaydi. Reja: Kaggle GPU (telefon tasdig'i, Save & Run All), LoRA, merge, GGUF.
  Colab foydalanuvchida "disconnected from backend" bergan.
- Birinchi vazifa: tool calling va o'zbekcha matn.
- Claude javoblari o'qitish ma'lumoti sifatida ishlatilmaydi (Anthropic qoidasi). Misollarni egasi yozadi,
  Claude xatolarni ko'rsatadi va skript yozadi.
- Yuborish va o'chirishdan oldingi ruxsat ilova kodida ham majburiy bo'lsin (yashirin buyruqlar xavfi).

## Ovoz (2-bosqich)
STT: Whisper (o'zbekcha moslangan). TTS nomzodlari: uzlm/sayro-tts-1.7B, repli-ai/lumo-uzbek-tts (~40 MB),
Anadilorg/Anadil_Uzbek_TTS, abbos2332/uzbek-tts. Litsenziyalari tekshirilsin.

## Dataset
Egasi o'zi yozishni tanladi (manba ko'rsatishni istamaydi). Reja (jami 300):
100 oddiy savol, 100 asbob chaqirish (ism/fayl qo'shimcha bilan), 50 ruxsat so'rash,
30 kasb maslahati (avval savol), 20 "bilmayman"/aniqlashtirish.
Bugungi task: 10 oddiy, 5 asbob, 5 ruxsat.

Fayl `data.txt`, misollar `---` bilan ajratiladi:

    S: savol
    J: javob
    ---
    S: buyruq
    A: send_telegram | to=Ali | text=...

`data.jsonl` ga o'girish (loyiha papkasida):

```powershell
$out = foreach ($b in ((Get-Content data.txt -Raw -Encoding UTF8) -split '(?m)^---\s*$')) {
 $m = @()
 foreach ($l in ($b -split "`r?`n")) {
  if ($l -match '^S:\s*(.+)') { $m += @{role='user'; content=$matches[1]} }
  elseif ($l -match '^J:\s*(.+)') { $m += @{role='assistant'; content=$matches[1]} }
  elseif ($l -match '^A:\s*(.+)') {
   $p = $matches[1] -split '\|'; $a = @{}
   $p | Select-Object -Skip 1 | % { $k,$v = $_ -split '=',2; $a[$k.Trim()] = "$v".Trim() }
   $m += @{role='assistant'; content=''; tool_calls=@(@{type='function'; function=@{name=$p[0].Trim(); arguments=$a}})}
  }
 }
 if ($m.Count -ge 2) { @{messages=$m} | ConvertTo-Json -Depth 10 -Compress }
}
[IO.File]::WriteAllLines("$PWD\data.jsonl", [string[]]$out); "$($out.Count) ta misol tayyor"
```

## Keyingi qadam
Egasi birinchi 20 misolni yozadi -> tekshiruv -> Kaggle notebook.
