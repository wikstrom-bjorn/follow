# Första jämförelsen: tillför Nous bättre scenarier till Follow?

**Resultat:** Den anpassade Nous-lösaren med provbibliotek gav flera konkreta nya testidéer, men inte underlag som jag skulle skicka vidare som beslutsstöd utan granskning. Jag skulle behålla det som en valbar idégenerator, inte göra det till ett beroende i första versionen.

## Körning

Två syntetiska produkter: automatisk ärendekö (K01) och automatisk schemapublicering (K02). Tre scenarier per metod och fall, totalt 18. Samma lokala modell, nemotron-3-nano:4b (d94b6dfae26d), samma produktunderlag, svarsfält och finalbudget. A = vanlig scenarioprompt. B = Follow med strukturerad kedja. C = samma Follow-prompt plus upp till tre analogiförslag från Nous-lösaren. Två extra genereringsanrop per C-fall; totalbudget och underlag var därför inte lika. Källkoden kom från Nous 4e772ef, men sökningen gjordes i ett litet handskrivet provbibliotek, inte i den ordinarie grafen. Ingen återinmatning till Nous, ingen molntrafik eller kunddata.

| Metod | Scenarier | Modellanrop | Summerad lokal API-tid | Granskningsintryck |
|---|---:|---:|---:|---|
| A: vanlig prompt | 6 | 2 | 8,1 s | Såg kösvans och appberoende. Några siffror saknar stöd och ett scenario misstar sena invändningar för en spärr mot publicering. |
| B: Follow utan Nous | 6 | 2 | 8,0 s | Lyfte granskningsarbete och invändningar utanför appen, men upprepade flera risker och angav vaga mått eller godtyckliga siffror. |
| C: Follow med anpassad Nous-lösare | 6 | 6 | 41,6 s | Fler konkreta alternativa lösningar och motprov; fortsatt problem med påhittad funktionalitet, svaga mått och godtyckliga gränser. |

Summerad API-tid är inte arbetstid och ska inte generaliseras till andra modeller eller datorer. Bedömningen är en första genomgång av dot, inte oberoende eller blind. En kopia utan metodetikett finns för senare granskare.

## Vad C tillförde, och vad som behöver rättas

- **K01, P03:2 / R01.** Låna köprincipen att lång väntan höjer prioriteten. Ingen annan variant föreslog den specifika motåtgärden. Jämför V1, V2 och V2 med denna regel på samma fiktiva kö; mät andelen ovanliga ärenden som överskrider en väntetid bestämd på förhand. Modellutkastet hävdade att V2 redan har denna regel och hittade på tidsgränser. Underlaget stöder inte det.
- **K02, P06:1–2 / R06 och R07.** Testa en separat kanal för invändningar och öva manuell reservpublicering när appen faller bort. A och B såg själva appproblemet; det nya är de specifika designalternativen, inte risken i sig. Testa om appfria invändningar blir registrerade och faktiskt kan ändra schemat, utan att bara mäta bemanningstäckning. Reservpublicering är ett förslag, inte en befintlig funktion i V2.
- Ingen metod visade empirisk påverkan eller en unik marknadsfördel. Scenariona är hypoteser och testerna ovan är föreslagna, inte utförda på produkterna.

## Beslut och nästa prov

Gör varje scenariorad explicit: **känt från källan / hypotes / föreslagen ändring / motprov / beslut vid utfall**. Stoppa påståenden om ny funktionalitet om det inte finns en källrad. Kräv jämförelse, mätvärde och på förhand fastställd beslutströskel, eller märk tröskeln som ej beslutad. Jämför därefter B, B med samma analogikort direkt i prompten, och B med Nous-lösaren, med jämförbar resursbudget. Lägg till nya fall och låt en oberoende bedömare använda den oetiketterade exporten. Först då kan vi skilja effekten av kuraterade analogier från effekten av lösaren.

[Förhandskriterier](KRITERIER.md) · [Indata](INDATA.json) · [Råsvar](KORNING.json) · [Oetiketterat granskningspaket](GRANSKNING_UTAN_ETIKETT.json) · [Körskript](kor.py)
