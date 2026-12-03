# Follow
*AI review before and after launch.*

Follow granskar vad som kan hända när en AI-produkt förändras eller börjar användas i större skala. Det kartlägger vilka som påverkas, utmanar antaganden och föreslår motprov. Nytta och risk bedöms för individ, bolag, ekosystem och samhälle.

## Status: lokal forskningsprototyp

- **Går att köra:** ett handgranskat terminaldemo med fiktiva teamuppgifter och scenariokort; kontroller som håller isär källor, teamuppgifter och invändningar.
- **Dokumenterat:** scenariometoden, separata statusar för fynd och beslut, samt krav på versionsbunden omprövning.
- **Inte klart:** tillförlitlig automatisk scenariogenerering. De lokala modellproven blockerades före export. Automatisk bevakning och omprovskö är inte byggda. Ingen kundpilot eller verifierad effekt i drift.

## Prova utan modell eller konto

Kör från projektroten med Python 3, utan extra paket:

```sh
python3 tools/verify_setup.py
python3 -B pilot/scenarioworkshop/workshop.py --manual-demo
(cd pilot/scenarioworkshop && python3 -B -m unittest -v test_workshop)
```

Demot använder handgranskade kort, inte ett modellanrop. Lägg till `--interactive` för att se produktkartan och mata in ändringar i terminalen. Modell- och Nous-proven är separata och används inte i startprovet.

## Läs vidare

- [Produktbeskrivning](PRODUKT.md) · [Krav](KRAV_FRAN_TJANSTEBESKRIVNING.md) · [Plan](PLAN.md) · [Marknadskartläggning](research/MARKNAD.md)
- [Scenariomatris](SCENARIOEXEMPEL.md) · [Ticketstatusar och omprövning](TICKETS_OCH_OMPROV.md)
- [Workshopens ramar](SCENARIOWORKSHOP.md) · [Första workshopprovet](pilot/scenarioworkshop/RESULTAT.md) · [Jämförelsen med Nous](pilot/nous-ablation/RESULTAT.md)
- [Mötesutkast](pilot/forsta-prov/RESULTAT.md) · [Granskningsspärr](pilot/bekraftelseprov/RESULTAT.md)

Testmaterialet är fiktivt. Lägg inte till kundmaterial, inspelningar, personuppgifter eller hemligheter. Arbetsnamnet **Follow** är inte varumärkeskontrollerat.
