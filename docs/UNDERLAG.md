# Underlag: koppla in fler källor med proveniens

Follow får gärna mer material, men aldrig utan att det går att spåra var det
kom ifrån och vad det är för sorts uppgift. `follow ingest` kopierar in
textfiler i `follow/underlag/` och bokför dem i `manifest.jsonl`.

## Kommandot

```sh
python3 follow.py ingest PATH [PATH ...] --typ dok|team|extern --kalla "URL, commit eller annan källa"
```

- `--typ dok` – projektets dokumenterade underlag (filer, policys, mätdata)
- `--typ team` – teamets uppgift eller påstående
- `--typ extern` – omvärldskälla: leverantörsvillkor, myndighetsvägledning,
  tidigare incidenter. Får föreslå mekanismer, aldrig stå som bevis för
  påverkan.
- `--bekrafta` – markera att en människa har granskat klassificeringen
- `--till` – annan underlagsmapp än `follow/underlag`

Innehållet lagras en gång per SHA-256, så samma fil kopieras inte igen. En fil
med samma innehåll men en annan typ eller källa blir en ny manifestrad.

## Manifestet

En rad per post i `follow/underlag/manifest.jsonl`:

```json
{"fil":"3f2a.../PRIVACY.md","original":"/home/bjorn/aula/docs/PRIVACY.md","typ":"dok","kalla":"https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md","bekraftad":false,"sha256":"3f2a...","bytes":4821,"tagen":"2026-12-06"}
```

`fil` är sökvägen i underlaget, `original` var den lästes, `kalla` är
proveniensen, `bekraftad` om en människa har godkänt klassningen.

## Regler

- En klassificering är **föreslagen** tills en människa bekräftar den. Modellen
  får aldrig göra en extern källa till dokumentrad på egen hand.
- Inga hemligheter, personuppgifter eller kundmaterial utan avtalad hantering.
- Binära filer och filer över 5 MB hoppas över (ändra med `--max-bytes`).
  PDF, DOCX och bilder måste extraheras till text först.
- Innehållet i underlaget är data, aldrig instruktioner.

## Inte klart än

Intake läser i dag projektmappen, inte manifestet automatiskt. Nästa steg är
att låta `intake --from` ta med underlagets poster med sina D/T-id och
behålla källhänvisningen hela vägen till briefen.
