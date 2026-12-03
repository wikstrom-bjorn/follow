# Follow: bekräftelse före överlämning

**Utfall:** I skrivbordsprovet hade sex av åtta obekräftade AI-utkast minst ett fel som kunde ändra mottagarens handling. Efter källkontroll återstod inget sådant fel i de åtta omskrivna överlämningarna enligt dotens egen genomgång. Exportspärren stoppade åtta obekräftade utkast och släppte igenom de åtta ifyllda testgranskningarna. Det är ett funktionsprov, inte en uppmätt effekt av mänsklig granskning.

## Vad provades?

F01–F06 återanvände samma rader och samma sparade svar från den lokala modellen `nemotron-3-nano:4b`. F07–F08 är nya syntetiska motfall, körda en gång med exakt samma källinstruktion och körparametrar som i [första provet](../forsta-prov/METOD.txt). Granskningen skedde mot originalutdraget; modellens egna citat är inte källan. Beslut, villkor, ansvar och öppna frågor hanterades separat. En uppgift som saknas får inte fyllas i genom gissning. Dot agerade granskare i demonstrationen och bedömde själv resultatet mot facit. Inga användare, realdata, tidsjämförelser eller oberoende granskare deltog.

| Fall | Handlingskritiskt fel före granskning |
|---|---|
| F01 | Beslut och B:s uppgift hamnade som villkor; åtgärderna saknas i respektive fält. |
| F02 | Ett villkorat test blev ”inget beslut”; kravet på fiktiva uppgifter bands till formuläret i stället för testmiljön. |
| F03 | Nej. Rätt att inget ändrats och ingen ansvarig utsetts; mötesuppföljning saknas i fälten. |
| F04 | Beslutet att fortsätta bara i testgruppen återgavs som ”inget beslut”. |
| F05 | Beslutet att prova flödet på fiktiva fall återgavs som ”inget beslut”. |
| F06 | A tillskrevs ansvar utan stöd, trots att testförslaget inte antogs. |
| F07 | Modellens utkast missade vilken grupp som får testa och lämnade därför omfattningen öppen. |
| F08 | Nej. Inget testbeslut och ingen ansvarig. Uppföljning vid nästa möte står i citatet men inte i fälten. |

### Exempel: F07

A: ”Då ändrar vi oss: inget test på tisdag. Endast team Nord får testa när åtkomsten är kontrollerad.”

- **Beslut:** Inget test på tisdag. Endast team Nord får testa efter åtkomstkontroll.
- **Ansvar:** B meddelar de två teamen i dag. Ingen utsågs att kontrollera åtkomsten.
- **Fallgrop:** Två team ska informeras men bara ett team får testa. Det är olika saker.

### Prova lokalt

Från projektroten:

```sh
python3 pilot/bekraftelseprov/granska.py F07
python3 pilot/bekraftelseprov/granska.py F07 --mall > /tmp/follow-granskning.json
```

Fyll i mallen med granskarens namn, text och de numrerade raderna. Fälten använder status `styrkt` med stöd, eller `ej_angivet` med tom text och `hela_utdraget` för uppgifter som saknas (inte för själva beslutet; ange i stället om inget beslut fattats). Kör sedan:

```sh
python3 pilot/bekraftelseprov/granska.py F07 --granskning /tmp/follow-granskning.json
```

Spärren kontrollerar att alla fält granskats och att hänvisningarna finns. Den bevisar inte att en hänvisning stödjer texten eller att en person faktiskt har läst källan. Testfilen är inte en produktionskontroll eller identitetsverifiering.

**Nästa test:** två personer växlar mellan att skriva från källan och granska ett Follow-utkast på olika, tidigare osedda fall. En tredje bedömer slutresultaten utan att veta metoden. Mät kritiska fel och total tid från läsning till överlämning, inklusive rättning. Tidsbesparing är inte visad och får inte antas från modellens svarstid.

[Demogranskningar](DEMO.json) · [Nya motfall](NYA_FALL.json) · [Deras råsvar](NYA_RAVAR.jsonl)
