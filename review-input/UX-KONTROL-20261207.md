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
Kandidat 722a83d7339aa5cd3c263082b28585e83951f078 er uploadet immutable med read-back. GitHub-kontrol 47794760504 bestod: AI-lag, browser-smoke og browser-home. Første kørsel fejlede på testens gamle klasseknapnavne; testselektorerne er rettet til også at acceptere de godkendte kompakte navne. Testbranch: codex/ux-candidate-check-20261207, commit 8983523c2a81059dfe8701324fbc532160f5e637. Intet merged eller aktiveret.

## Overskrifter, efterfølgende udkast
Overskriftpar er vurderet enkeltvis. Bl.a. beholdes spørgsmålene om toårs top og selskabernes hovedsæder, mens månedskalenderen kaldes »Afkast måned for måned«, og udbytteafsnittet beskriver den valgte klasse. Fondsidentiteten øverst bevares. Mobilens fold-ud-overskrifter er rettet tilsvarende. Ingen generel skjulning af alle små overskrifter.

De fem ændrede kildefiler er syntakskontrolleret, git diff --check bestod, og den lokale side er kontrolleret i desktop og ved 390 px med de aktuelle Azure-data. En afhængighed af en fjernet eyebrow i production-embed.js er rettet; genindlæsning gav ingen nye konsolfejl. Lokal forhåndsvisning bruger en lokal dataproxy og cachebrydning, som ikke indgår i produktionskoden.

Overskriftændringerne er nyere end kandidat 722a83d7 og indgår derfor ikke i den beståede GitHub-kørsel. Før offentlig aktivering kræves ny immutable kandidat og kontrol af den samlede udgave. Live-pointeren er fortsat uændret på 8635c1fd8da7227940774555f051c361399dfa62. Den private korrelationsforklaring er separat og afventer Christians gennemsyn før offentlig integration. Bestyrelsesfeedback er et separat åbent spor.

## Endelig kandidat 55eff8b2
Christian autoriserede færdiggørelse og publicering 7. december. Kandidaten er 55eff8b2b854d9d3abdd142e78a7095ebfb25ad5, med 2.334 filer og fuld read-back-verifikation. Syv konkret matchende overskrifter vises kun én gang på mobil, også når fold-ud-afsnittet er åbent; særskilte underoverskrifter bevares. Desktop er uændret af denne mobilregel.

Brugerens nye bifund på temasiden er rettet: »Henter vigtig information …« blev aldrig erstattet, fordi v18-afkast.js krævede metodeoplysninger fra det pensionerede porteføljedatasæt. Temasiden har ingen afkastgraf, og benytter nu den eksisterende risiko-/dokumenttekst direkte i HTML. Det gamle afkastscript indlæses ikke længere på temasiden. Risikooplysning, prospekt og begge KID-links er kontrolleret i den uploadede udgave, herunder mobilvisning. Ingen ændring af finansielle beregninger eller klassificering.

Den endelige kandidat testes af GitHub-run 47809734707. Monitor-PR #45 tilføjer kontrol af temasidens informationsafsnit, accepterer kompakte klasseknapper og opdaterer den forventede release. PR og pointer afventer dette runs resultat. Snapshot- og pointertests: 2 + 8 bestået. Den tidligere kandidat d35e6601 bestod run 47808398599, men det erstatter ikke testen af den endelige kandidat.

## Udgivet og verificeret kl. 12.31 dansk tid
Endelig release 55eff8b2b854d9d3abdd142e78a7095ebfb25ad5 aktiveret 2026-12-07 11:31:33Z efter vellykket GitHub-run 47809734707: 13 AI-lagkontroller, 56 smoke-kontroller og 2 browserrejser. PR #45 merged til main som c139f8ee04bb285318bf48f22a40a2fa309bbd97. Pointer læst tilbage; hosts uændrede. Ovenstående afventende status er dermed afsluttet.

Den offentlige Wix-temaside er efter aktivering kontrolleret: iframe peger på 55eff8b2, og vigtig-information-indhold viser risikooplysning, prospekt samt PMINDI/PMINDIAKK KID-links. Ingen hængende hentetekst. Privat korrelationsforklaring er fortsat kun på privat dashboard.

Den separate read-only feed-health-kontrol 11:33Z er IKKE grøn. Den finder katalog-/temauoverensstemmelser, manglende registerposter NL00150021T1 (Schmid Group) og US74768U1007 (Quantum Space), Vertiv-temaklassifikation samt forældet X-publicering (sidst 03.12 kl. 01:35Z) og top-ti research. Disse er data-/driftsopgaver, ikke løst af denne frontendudgivelse. Næste driftsopgave er at efterprøve fundene mod aktuelt register og datakilder før rettelse; ikke at skjule alarmerne. Resultater ligger i graf-ux-evidence-20261207/health-runtime. Publiceringsbevis: graf-ux-evidence-20261207/activation-proof.json.
