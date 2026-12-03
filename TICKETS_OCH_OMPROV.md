# Follow: fynd, beslut och omprövning

Follow är projektets konstruktiva motstånd. Den ska utmana ett antagande när det kan påverka beslutet, visa vad som stöder invändningen och föreslå både ett motprov och en annan väg framåt. Den ska inte hålla med på begäran eller invända utan skäl. Starkt motunderlag ska kunna få Follow att ändra uppfattning.

## Två oberoende statusar

| Fyndstatus | När den gäller |
|---|---|
| `Open` | Fyndet är nytt, tidigare underlag gäller inte längre eller frågan är ännu inte bedömd för nuvarande version. |
| `Known issue` | Relevant underlag visar att problemet finns och fortfarande gäller den granskade versionen och kontexten. |
| `Pending retest` | En ändring eller åtgärd finns men utfallet behöver prövas. Ett teambesked ersätter inte ett test. |
| `Solved` | En behörig granskare har verifierat ett dokumenterat utfall mot på förhand satta kriterier för just denna version och användning. |
| `Not substantiated` | Underlaget styrker inte fyndet. Dokumentera vad som har kontrollerats och vad som skulle få frågan att öppnas igen. Inte samma sak som riskfri. |

| Beslutsstatus | När den gäller |
|---|---|
| `Undecided` | Ingen behörig beslutsägare har fattat beslut för denna omfattning och version. |
| `Fix before rollout` | Beslutsägaren kräver att åtgärd och omprov föregår införande. |
| `Proceed with limits` | Beslutsägaren tillåter en avgränsad väg framåt. Gränser, uppföljning och stoppsignal dokumenteras. |
| `Risk accepted` | Behörig beslutsägare accepterar en dokumenterad kvarvarande risk utan att gå emot Follows uttryckliga rekommendation. |
| `Team override` | Behörig beslutsägare väljer annat än Follows dokumenterade rekommendation. Spara vilken rekommendation, skäl, omfattning, beslutsägare och vad som utlöser omprövning. Överstyrning ändrar inte fyndstatus och upphäver inte bindande krav. |

Visa båda bredvid varandra. `Known issue` + `Team override` betyder att arbetet kan ha fått gå vidare trots ett dokumenterat problem. Även när `Solved` gäller för ett enskilt fynd finns inget automatiskt produktgodkännande.

## Minsta spårbarhet

Ge varje fynd ett stabilt ID och en revisionshistorik. Spara produktversion och kontext, scenarion och berörda grupper, antagande och orsakskedja, källor och motbelägg, osäkerhet, rekommendation och möjliga alternativ, omprovskriterium samt test-ID och faktiskt utfall när det finns. Märk om underlag är teamets uppgift, en hypotes eller ett observerat utfall. Beslut har egen händelse med roll, identitet, datum, skäl, version, omfattning, villkor och uppföljning. Historiska bedömningar redigeras inte i efterhand; en rättelse får en ny händelse.

## Versionsbyte utlöser granskning

1. Registrera versionen och ändringen, till exempel ny funktion, ny leverantör, ändrad målgrupp eller ändrade krav i faktisk drift. Knyt ändringen till antaganden, scenarion och fynd.
2. En ändring som kan påverka slutsatsen ska köa omprov av gamla relevanta scenarion **och** generera nya scenarion för den nya situationen. Är påverkan oklar öppnas den för bedömning i stället för att ignoreras. En oväsentlig ändring ska inte utlösa samma arbete; motivera varför.
3. Gör ett nytt bedömningsvarv: vad håller, vad blev inaktuellt, vem vinner eller bär risk nu, vad är fortfarande okänt och vilken observation kan ändra beslutet? Gamla utfall visas som historik. För omprövad omfattning är beslutet `Undecided` tills behörig person fattat ett nytt beslut.
4. Skilj **nya scenarier och hypoteser** från **körda tester och belägg**. En ny AI-analys är inte ett uppmätt utfall. Merarbete, förskjuten risk och följder på individ-, bolags-, ekosystem- och samhällsnivå får inte försvinna vid omprov.

## Acceptansfall före bygge

| Prov | Förväntat utfall |
|---|---|
| Teamet skriver ”vi har löst det” utan testunderlag. | Inte `Solved`; behåll fyndet eller sätt `Pending retest` om en konkret ändring finns. |
| Beslutsägaren går emot pausrekommendation på en version med belagt problem. | `Known issue` + `Team override`; ingen ändring av evidensstatus. |
| En ändring klarar förhandsbestämt test och relevant motfall i en preciserad version. | Granskare kan sätta `Solved` för den versionen; beslutet uppdateras inte automatiskt. |
| Frivillig pilot blir obligatorisk. | Gamla avgränsade slutsatser används inte som klartecken. Köa gammalt omprov och nya scenarion, exempelvis om möjlighet att avstå och vem som får extra arbete. |
| Endast namnet på en intern knapp ändras, utan ändrad funktion eller betydelse. | Logga varför inget nytt omprov behövs. Behåll tidigare historik. |

[Maskinläsbart, fiktivt exempel med versionshistorik](data/ticketexempel.json). Det här beskriver önskat beteende; automatisk bevakning och omprovskö är ännu inte byggda.
