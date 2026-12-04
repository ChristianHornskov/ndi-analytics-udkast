# Fortsæt mandag 7. december 2026

## Stoppunkt fredag 4. december
Christian lukker computeren og bad om et naturligt stoppunkt. **Intet fra denne gren er publiceret.** Arbejdsudgaven er ikke færdigtestet og må ikke aktiveres endnu.

Repo: C:/Users/chris/Documents/Codex/graf-ux-20261204
Gren: codex/graf-ux-20261204, base 33287982.
Kode: docs/energi-konkurrence/v19-review.
Senest kendte live-release: 8635c1fd8da7227940774555f051c361399dfa62. Genlæs pointer før releasearbejde.

## Indarbejdet, men skal browserkontrolleres
- PMINDI/PMINDIAKK valg gemmes i sessionStorage via NDI_FUND i live-session.js. Portfolio/app og widget/app starter med valgt klasse. Portfolio.js hardkodede selected=0 og funds[0] er fjernet. Live-temavægte og SpaceX-historik vælger klasse. Klassebetegnelse gul. Akkumulerende viser ikke PMINDIs udlodninger og viser ikke CAGR under ét år.
- Mobilgrafens procentakse flyttet til venstre i widget/homepage-patch.js og portfolio/mobile-figures.js. Minimal 40px venstre og 0px højre margen.
- widget/mobile-return-card.js og assets/css/mobile-return-card.css samler klassevalg, tal og graf i ét mobilkort. Bevarer originale beregninger og kontrolhandlers. Desktop skal forblive uændret. Signaturlinjer er SVG centreret ved teksten, ved siden af Totalafkast/Kurs. Total og CAGR vises begge, gentaget datointerval skjules kun ved siden-start-visning med gyldig graf.
- Highs: adskilte dynamiske afstands- og dækningsmål, gul dækning, alle værdier fra highs.json. Histogram bevaret.
- Chipforklaring litografi, starttekst og trin/lagsangivelse; animation med fem lag og fire trin pr. lag bevaret.
- Ental i ukendt temaposition; råstofkortets tekst; Anthropic-læsenavn via valideret ISIN-identitet, rånavn bevares i data og title.

## Teststatus: IKKE godkendt endnu
Alle ændrede JavaScript-filer samt den nye mobile-return-card.js bestod node --check. git diff --check fandt kun en blank linje med whitespace; rettet.
En indledende headless Chrome-kørsel blev startet med quick-check-ux.py, men gav ikke et færdigt resultat inden stoppunktet. Dette tæller IKKE som bestået browsertest. Serveren på localhost:8766/testsession skal afsluttes før nedlukning, hvis de stadig kører. Testkode gemmes i review-input/ux-test/.

## Næste arbejde — begynd her
1. Kør den reelle side i headless browser mod validerede Azure-data. Undersøg eventuelle renderfejl først; især samspillet mellem render-wrappers, mobile-return-card.compose(), mobile-review og resize. Ingen påstand om færdigt design før screenshots er set.
2. Test hele turen PMINDI → AKK i widget → portefølje → tema → selskab → tilbage, begge klasser, også Wix-indlejret kandidat. SessionStorage skal virke inden for samme Azure-origin under Wix. Undersøg tab/tilbage-knap og lagring blokeret; ingen ændring i hostens URL-protokol er lavet.
3. Find resterende faste PMINDI-tekster/vægte på tema- og selskabssider. Ændr kun oplysninger om den viste klasse, ikke specifikke dokumentlinks/ISIN eller historiske citater. Widgetvalg opdaterer ikke DAGENS_TAL på samme side endnu; efter navigation dannes det på ny. Kontroller, om noget på widgetten bruger gammel DAGENS_TAL.
4. Kontroller nye mobile wrapperflytninger på 320,390,700,701,1440px, skift størrelse begge veje, klasse og periode og kurs/total, tooltip/piletaster, manglende årshistorik. Kontrollér stylesheet-URL, skjulte dobbeltlabels og underliggende selectors ved omlægning.
5. Kontrollér faktiske class-data (antal/vægte/afkast), coverage fra rows vs formue, Anthropic-visning og link med rånavn+ISIN bevaret. Chip start+trin+gentagne lag+reset.
6. Opdatér eventuelle kildegeneratorer, så nye builds ikke overskriver rettelserne. De berørte genererede filer er rettet; generatorgennemgang mangler.
7. Lav screenshots mod accepterede mockups: C:/Users/chris/Documents/Codex/ux-mockups-20261204/runde-3 (01,03,04) og runde-2/02. Brug ægte render, ikke frozen HTML.
8. Normal immutable release/readback/manifests og kandidatbrowsertest jf. C:/Users/chris/Documents/Codex/system-review-source-20261203/integrations/wix-review/README.md. Live pointer er urørt. Brugeren bad om rettelser klar, så de kan lægges ud; afklar aktivering først når kandidaten er konkret og færdigtestet.

## Godkendt designomfang
Punkt 1,2,3,4,7,8,9,10 accepteret. 5 og 6 afvist: bevar bred porteføljeindgang og temakort først. Bevar eksisterende portfolio-hero-design, tilføj kun korrekt klasse og tal. Mobilkort én samlet kasse. Procenter venstre. Både total og CAGR. Signatur ved modevalg med centrerede streger. Gul dækningsværdi. Ingen generel redesign eller ændring af fondsstrategi.

## Ny mandagsopgave: bestyrelsesfeedback
Læs også BESTYRELSESFEEDBACK-20261204.md. Christian vil have selvstændig kritisk vurdering af rigtigt/forkert, ikke blind implementering. Kontroller reelle fejl først. Forklar hvordan synlige stavefejl blev overset, og forbedr kontrolmetoden; gæt ikke på årsagen og påstå ikke fuld kontrol uden bevis.
