# Graf-UX, kontrol 7. december 2026

## Omfang
Godkendte forslag 1, 2, 3, 4, 7, 8, 9 og 10 fra fredagens billedgennemgang. Forslag 5 og 6 er fravalgt. Ingen ændring af fondsstrategi eller beregningsgrundlag.

## Rettelser under den faktiske browserkontrol
- AI-kort og selskabernes kursmodul fulgte stadig PMINDI; begge følger nu den valgte klasse.
- Fondsidentitet, faktaark-link og aktuelle andelsforklaringer følger også klassevalget. Specifikke juridiske produktbeskrivelser og kildetekster er bevaret.
- Mobilkortets kontroller står over kurven, signaturstreger er centrerede, og wrapperne fjernes korrekt ved skift til desktop.
- Procenter afrundes efter fjernelse af binær beregningsstøj ved ti decimaler, så -14,249999999999996 og -14,25 vises ens. Beregningsdata er ikke ændret.
- Den historiske V18-generator stopper før overskrivning af V19 med live-data.

## Gennemførte kontroller
- Lokal browser mod hashverificerede Azure-data: 320, 390, 700, 701 og 1440 pixels. Ét mobilkort, ingen ekstra toolbar efter desktopskift og ingen vandret overflydning ved 320.
- PMINDI → AKK i widget → portefølje → tech → Chips → Kioxia. Vægte, klasseangivelse og faktaark fulgte valget. Tilbage til PMINDI i widget → portefølje gav PMINDI.
- AI-kort observeret med PMINDIAKK og den valgte klasses vægte. Alle seks lag og carousel slutkontrolleres på kandidaten.
- Kurs/totalafkast og utilgængelig 1-årsperiode kontrolleret. Ingen CAGR for kursdatoer før ét år. Dagens seneste officielle NAV er 04.12.2026, altså før AKKs etårsdag 05.12.2026.
- Chipanimationens start og første trin kontrolleret. Resten slutkontrolleres på kandidaten.
- Alle ændrede JS-filer syntakskontrolleret. Regressionstest for forskellige positioner i AI-rejsens to klasser bestået. 2 snapshot-tests og 8 pointer-tests bestået.
- Første datasæt: review-release 050941ef0a55e29539bf3f22a59e2a99b14eeb458e30ecd94975c0dd4b785008. Derefter opdateret til 929d0c7f53f08a28de10fab3b81bfac818b9a2c94d2e4f083d43f45afcea5514, rapport 07.12, beholdning/NAV 04.12. Alle otte obligatoriske filer SHA256-verificeret.

## Udestår før aktivering
Immutable upload/readback, kandidatens AI-/smoke-/hostkontroller, endelig visuel kontrol og godkendelse af aktivering. Live-pointeren er uændret på 8635c1fd8da7227940774555f051c361399dfa62. Bestyrelsesfeedback er et separat åbent spor.
