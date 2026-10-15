# SoulBeat designsystem

Version 1, 2026-10-15. Källan för allt som byggs på soulbeat.se, av människor och av Claude. Samma regler finns som designsystem i claude.ai: https://claude.ai/artifact/TfKjMB6R528qbitHXxRZif (privat tills Alexis delar det).

Det här steget bygger inte om sajten. `index.html` är fortfarande Gryning (Instrument Serif, Manrope, kräm och rost) och bryter mot reglerna nedan tills ombyggnaden görs.

## Filer

| Fil | Vad |
|---|---|
| `design/tokens.json` | Alla tokens i W3C Design Tokens-format (DTCG): råskalor, två teman (dag, kväll), typografi, rum, radier, kanter, bildgränser |
| `design/soulbeat-tokens.css` | Samma tokens som CSS-variabler, genererad. Redigera inte för hand |
| `design/soulbeat-komponenter.css` | Komponenterna (prefix `sb-`), läses efter tokens |
| `design/fonts/` | Anybody och Familjen Grotesk, subsettade woff2 med OFL-licensen kvar (43 kB totalt) |
| `design/logga/` | Solpuls platt i tre varianter, favicon, ordbild som konturer, gamla Solpuls för jämförelse |
| `design/kontrast.md` | WCAG 2.2 och APCA för varje textpar i båda teman |
| `design/budget.json`, `design/lighthouserc.json` | Lighthouse-budget (format för Lighthouse ≤ 11 respektive Lighthouse CI) |
| `design/test/` | Skärmdumpar av testsidan (375 och 1440 px) och första skärmen för de fem jämförda sajterna plus Gryning |
| `design/verktyg/` | Skripten som tog fram paletten (`palett.py`, k-means i OKLab), skalorna (`skalor.py`) och alla tokenformat (`tokens_gen.py`) |

Så här kopplas det in i en sida:

```html
<link rel="preload" href="/design/fonts/anybody-soulbeat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/design/soulbeat-tokens.css">
<link rel="stylesheet" href="/design/soulbeat-komponenter.css">
<body class="sb">
```

Ändra en färg eller storlek i `design/verktyg/tokens_gen.py` (eller `skalor.py` för råskalorna) och kör om, så hålls JSON, CSS och kontrasttabellen i takt. Uppdatera sedan designsystemet i claude.ai med samma värden.

## Komponenter

| Komponent | Klass | Regel i korthet |
|---|---|---|
| Hero | `header.sb-hero.sb-falt-sol` | Vänsterställt, bara ordet SoulBeat i h1, takten och datumet, alexis-dans i färg. Ingen brödtext på solfältet |
| Premiärblock | `.sb-premiar` | Takten med riktiga fredagar, `.sb-siffra` för 27.11 och 08–12, `dl` för plats och pris |
| Knapp | `.sb-knapp`, `.sb-knapp--linje` | Fyrkantig, 2 px kant, minst 48 px hög. Byter färg själv i fält |
| Nyhetsbrev | `.sb-nyhetsbrev` | Netlify-attributen exakt som i REDESIGN-BRIEF. Fel med ord |
| Bildvalv | `figure.sb-bildvalv[data-kvalitet]` | Gråskaletryck på färgfält, maxbredd efter bildkvalitet |
| Kalenderknappar | `ul.sb-kalender` | Google (UTC), .ics, webcal, i den ordningen. Fasta knapptexter |
| Upplägget | `ol.sb-upplagg` | Fem delar i ordning med ordningsord, aldrig klockslag |
| Frågor | `details.sb-fraga` | På grund, fyrkantig +/– markör, inga linjer |
| Citat | `figure.sb-citat` | Ordagrant med förnamn, på trumskinn, inga dekorcitattecken |

Varje komponents fullständiga regler och en levande förhandsvisning finns i designsystemet i claude.ai.


## Är och är inte

| SoulBeat är | SoulBeat är inte |
|---|---|
| En morgon: dagsljus, 08–12, te efteråt | Natt, klubbmörker, laser, neon |
| Fri dans utan steg, kroppsligt och svettigt | Yogastudio, stretch, "hitta din inre frid" |
| Levande musik: shamantrumma, kora, handpan, gong | DJ-bås, lineup, headliners |
| Gemenskap: man kommer ensam och går hem med folk | VIP, exklusivitet, "community" som säljord |
| Jordnära: trägolv, mossa, orange tyg, bara fötter | Wellness-app: pastell, gradientbollar, mjuka kort |
| Lokalt i Malmö, en fredag i månaden | Festival, retreatresa, Bali |
| Nyktert som en självklarhet | Nykterhetskampanj, pekpinne, "sober curious" |

## Förbjudet

Det här är vad en AI-modell väljer när ingen säger emot. Inget av det får användas, inte ens "bara lite".

- **Typsnitt:** Inter, Manrope, Instrument Serif, Fraunces, DM Sans, DM Serif, Space Grotesk, Playfair Display, Cormorant, Bricolage Grotesque, Karla, Poppins, Montserrat, Outfit, Plus Jakarta Sans, Geist. Inte heller systemtypsnitt som "val".
- **Färg:** krämpapper med en enda accentfärg. Lila-till-rosa-gradienter (SoulBeats gamla #ff4f2e → #ff4fa3 → #b84dff). Gradienter över huvud taget, i bilder och knappar. Nästan svart bakgrund med en ensam neonaccent.
- **Form:** rundade kort med mjuk skugga. Pillerknappar. Glas och oskärpa bakom paneler. Bento-rutnät. Valvformade bildramar.
- **Rörelse:** fade-up på sektioner, parallax, kort som lyfter vid hover.
- **Layout:** centrerad hero med rubrik, underrubrik och två knappar. Tre ikoner i rad. En liten etikett i versaler med bred spärrning ovanför varje rubrik. Tunna linjer mellan faktarader.
- **Motiv:** randig halvsol (synthwave), pulslinjer som dekor, ett kursivt ord i accentfärg mitt i rubriken, emoji.

Pulslinjen finns kvar på ett enda ställe: i loggan Solpuls. Ingen annanstans.

## Text

- Skriv **SoulBeat** i ett ord, stort S och stort B. Aldrig Soul Beat, Soulbeat eller SOULBEAT i löptext.
- **Louna** stavas så, aldrig Luna. Hennes fullständiga namn är Louise Carmvall.
- Tilltala läsaren med *du*. Arrangörerna säger *vi*.
- Meningsversaler i rubriker och knappar: "Lägg till i Google Kalender", inte "Lägg Till I Google Kalender".
- Inga utropstecken, inga emoji, inga frågor som rubriker.
- Ordet *nykter* står bara i FAQ, som ett lugnt svar. Aldrig i rubriker, knappar, annonser eller kalendertext.
- Klockslag skrivs 08–12 med tankstreck (–), inte bindestreck. Datum: fredag 27 november, kort form 27.11.
- Skriv inte ut tider för delarna av morgonen. Upplägget formas efter månadens tema.
- Exempel på rätt ton, från sajten: "Börja dagen i kroppen, inte i huvudet." "Kom och gå som du vill."

## Färg

Paletten är hämtad ur bilderna med k-means i OKLab: Lounas orange kläder, mossan och vårgrönskan i trädgården, trumskinnet, jorden. Den bärs av **fält**, inte av en accent. En sida är en serie fullbreda färgband.

- `falt-sol` (terrakotta-500): heron och premiärblocket. **Bara stor text på sol:** 24 px fet eller 36 px och större, i `text-pa-sol`. Kontrasten är 6,1:1 i WCAG men bara Lc 46 i APCA, så brödtext på sol läggs i en `.sb-platta` (grund-färgad yta) eller flyttas till ett annat fält.
- `falt-mossa` (mossa-300): band för nyhetsbrev och "för vem". Brödtext går bra, `text-pa-mossa`.
- `falt-trumskinn` (ockra-200): citat och de lugna delarna, meditation och lounge. `text-pa-trumskinn`.
- `falt-jord` (jord-900, i kvällstema jord-950): sidfot och kalendersektion. Högst två per sida. Brödtext i `text-pa-jord`, rubriker och knappar i `accent-pa-jord`.
- `grund` (linne): löptext, FAQ, formulär. Linne är nästan vitt med en grön ton. Byt den aldrig mot kräm.
- Två fält i samma färg ligger aldrig direkt efter varandra. Ordningen sol → grund → mossa → grund → trumskinn → jord fungerar.
- `text-lank` är understruken. På fält blir länken samma färg som texten och behåller understrykningen.
- `fel` och `bekraftelse` står alltid med ord ("Det där ser inte ut som en e-postadress"), aldrig bara som färg.
- Råskalorna (terrakotta, mossa, ockra, jord, steg 50–950) är OKLCH med samma ljushetssteg i alla fyra: 0,975 · 0,95 · 0,90 · 0,84 · 0,76 · 0,68 · 0,58 · 0,48 · 0,38 · 0,27 · 0,19. Använd de semantiska namnen i komponenter, råskalan bara när en ny semantisk token behövs.

Kontroll 2026-10-15, båda teman, alla par i tokens.json: WCAG 2.2 AA klaras överallt. APCA klaras överallt utom solfältet, som därför är begränsat till stor text enligt ovan.

## Typografi

Två familjer, båda självhostade woff2 med variabla axlar.

- **Anybody** (`--font-visning`), Etcetera Type Co, OFL. Bredd-axel 50–150 %. Bredden är SoulBeats rytm: smal och tung för det snabba (namnet, rubriker), bred och lugn för etiketter. Vald för att ingen av AI-standardfamiljerna har en bredd-axel som kan bära tempo, och för att en fil täcker alla rubrikstilar.
- **Familjen Grotesk** (`--font-text`), Familjen STHLM, OFL. Svensk grotesk med tydliga å, ä och ö, läser bra i 18 px. Ingen kursiv laddas.

Skalan är en ren kvart, 4:3, med bas 18 px: 18 · 24 · 32 · 42,67 · 56,89 · 75,85 · 101,13 · 134,84 · 179,79. Kvarten är ett musikaliskt intervall och ger tydliga hopp.

| Stil | Familj, vikt, bredd | Desktop | Mobil | Används till |
|---|---|---|---|---|
| `ordbild` | Anybody 900, 62 % | 179,79 px | 23vw, minst 75,85 px (86 px vid 375) | Bara namnet SoulBeat i heron |
| `rubrik-1` | Anybody 850, 75 % | 56,89 px | 42,67 px | h2 |
| `rubrik-2` | Anybody 800, 85 % | 32 px | 24 px | h3 |
| `siffra` | Anybody 800, 110 %, tabellsiffror | 42,67 px | 32 px | Datum, klockslag |
| `etikett` | Anybody 700, 140 % | 18 px | 18 px | En bred rad, högst en per vy, gemener utom egennamn ("morgondans i Malmö") |
| `ingress` | Familjen 500 | 24 px | 20 px | Första stycket |
| `brodtext` | Familjen 400, radavstånd 1,6 | 18 px | 18 px | All löptext, max 62 tecken per rad |
| `knapptext` | Familjen 600 | 18 px | 18 px | Knappar, fältetiketter |
| `liten` | Familjen 500 | 14 px | 14 px | Bildtext, hjälptext. Aldrig mindre |

Responsiva storlekar finns som `.sb-ordbild`, `.sb-rubrik-1` osv i bundle.css (clamp mellan mobil och desktop). Rubriker bryts med `overflow-wrap: anywhere`, så långa sammansatta ord inte skjuter ut sidan.

Ordbilden "SoulBeat" sätts i en färg och en vikt. Inget kursivt Beat, ingen färgskiftning mitt i ordet.

## Takten

Den fjärde fredagen i månaden är SoulBeats datum. Takten (`.sb-takt`) visar månadens fredagar som fyra cirklar och fyller den fjärde: 6 · 13 · 20 · **27** november. Den är ett datum, inte dekor: använd den bara där ett datum står, med riktiga fredagar för månaden. Har en månad fem fredagar visas fem cirklar och den fjärde fylls.

Den fyllda cirkeln får ett enda slag (900 ms) när sidan laddats. Det är sajtens enda animation. `prefers-reduced-motion` stänger av den.

## Form

- `radie-0` på allt: fält, knappar, bilder, formulär. SoulBeat är fyrkantigt.
- `radie-1` (2 px) bara på inmatningsfält.
- `radie-rund` bara på takten och solen i loggan.
- Kanter: `kant-2` på knappar och fält, `kant-3` på fokusring och takt, `horisont` (6 px) under heron. Horisonten under heron är samma linje som i loggan.
- Inga skuggor. Djup skapas av färgfält.
- Fokus: `fokus`, 3 px heldragen med 3 px avstånd. På `falt-jord` byts den till `accent-pa-jord`.

## Bilder

Bara `alexis-dans.webp` är skarp i fullbredd. Resten är uppskalade och mjuka. Därför trycks bilderna: gråskala multiplicerad på ett färgfält (`.sb-bildvalv`). Trycket döljer mjukhet och knyter ihop foton från olika miljöer.

| Kvalitet | Filer | Max visningsbredd | Behandling |
|---|---|---|---|
| skarp | alexis-dans | `bild-max-skarp` 1400 px | Färg (`.sb-bildvalv--farg`), object-position 62 % 12 %. Bara i heron |
| god | louna-shamantrumma | `bild-max-god` 960 px | Tryck på trumskinn |
| mjuk | alexis-gitarr, alexis-piippo, louna-trad-meditation, louna-ponyo-eld, louna-dans-1, louna-dans-2, louna-ponyo-dans-glad, louna-grounding, soulbeat-altare | `bild-max-mjuk` 560 px | Porträtt (alexis-piippo, louna-trad-meditation) på trumskinn, dans och miljö på sol. `--mork` på alexis-gitarr, alexis-piippo och soulbeat-altare |
| mjukast | louna-kora, louna-handpan, louna-gong-meditation, louna-gong-ljus, louna-ponyo-ramtrummor | `bild-max-mjukast` 320 px | Alltid tryck |
| används inte | louna-ponyo-dans | – | För suddig |

- Mörka foton (alexis-gitarr, soulbeat-altare) får `.sb-bildvalv--mork`, som ljusar upp före trycket.
- Motljusbilden alexis-gitarr tappar ansiktet i trycket. Använd den högst 320 px bred eller inte alls.
- Sätt `data-kvalitet` på varje `figure.sb-bildvalv`. Det spärrar bredden.
- Bilder får aldrig valv, cirklar eller rundade hörn.

## Logga

Solpuls behålls som idé: en halv sol, horisontlinjen slår ett hjärtslag upp genom solen, viewBox 0 0 120 72. Två saker togs bort, eftersom de är AI-standard och krockar med förbjudet-listan: gradienten i solen och den ljusa randen över den (synthwave-solen). Solen är nu en platt färg.

- `solpuls.svg`: på linne, mossa och trumskinn. Sol terrakotta-500, linje jord-950.
- `solpuls-pa-sol.svg`: på solfältet. Sol ockra-200, linje jord-950.
- `solpuls-pa-jord.svg`: på jordfältet. Sol terrakotta-500, linje linne.
- `favicon.svg`: kvadrat i jord-950.
- `ordbild.svg` och `ordbild-ljus.svg`: namnet i Anybody 900 / 62 % som konturer, för OG-bilder och tryck där typsnittet inte finns.
- `solpuls-gryning-original.svg`: loggan som den ser ut live 2026-10-15, för jämförelse. Används inte i nytt material.

Minsta bredd för märket: 40 px. Fritt utrymme runt märket: halva solens höjd.

## Laddning

Typsnitten självhostas från `/design/fonts/` och laddas från samma domän, utan Google Fonts.

| Fil | Axlar | Tecken | Storlek |
|---|---|---|---|
| anybody-soulbeat.woff2 | vikt 600–900, bredd 50–150 | latin bas + å ä ö é ü – ” … → · © ° | 32,2 kB |
| familjen-grotesk-soulbeat.woff2 | vikt 400–700 | samma | 10,8 kB |

Totalt 43 kB, två förfrågningar. Licenstexten (OFL) ligger kvar i filerna. Förladda Anybody (`<link rel="preload" as="font" type="font/woff2" crossorigin>`), låt Familjen Grotesk ladda med `font-display: swap`. Budget: typsnitt högst 60 kB och högst 2 filer.

Heroibilden är sidans största element (LCP). Förladda den med `<link rel="preload" as="image" fetchpriority="high">`, ge `img` `fetchpriority="high"` och `width`/`height`, och leverera en 750 px bred version till mobil via `srcset`. Testbygget 2026-10-15 utan detta fick LCP 4,0 s; budgeten är 2,5 s. Alla bilder under heron får `loading="lazy"`.

## Kontroll: testsida byggd av en annan agent

En separat agent fick bara designsystemet i claude.ai och sajtens text som ren text. Den fick inte se soulbeat.se, `index.html` eller arkivet. Den byggde hela sajten på cirka nio minuter.

- **Resultat:** ingen horisontell scroll på 375 och 1440 px, inga konsolfel, Netlify-formuläret med rätt attribut. Sidan känns igen som SoulBeat utan att likna Gryning: solfält, ordbild, takt, breda rubriker och tryckta bilder. Se `design/test/`.
- **Den följde reglerna där innehållet sa emot:** flyttade tagline och knappar ur heron, bytte heroibild till alexis-dans och tog bort etiketterna ovanför varje h2.
- **Den hittade 14 luckor**, som nu är åtgärdade i systemet: sökväg och `font-stretch` för typsnitten, var loggorna finns, regel för temat (sajten är alltid `dag`), menyn (fyra länkar från 768 px, bara Kalender på mobil), introt efter heron, gemener i etiketten, klockslag som bröts vid tankstrecket (`.sb-nobr`), saknat ©-tecken i typsnittet, ordbildens mobilstorlek, fasta texter på kalenderknapparna, regel för tacktext, val av tryck per bild, och tre saknade komponenter (Upplägget, Frågor, Citat).
- **Kvar efter testet:** introt i testsidan hängde löst mot nästa rubrik. Det är nu en egen regel (`.sb-intro`) men inte omtestat. LCP blev 4,0 s eftersom heroibilden inte förladdades. Regeln står nu under Laddning.

### Jämförelse med livesajten

| | soulbeat.se (Gryning) | Testsidan (designsystemet) |
|---|---|---|
| Typsnitt | Instrument Serif + Manrope (AI-standard) | Anybody + Familjen Grotesk |
| Färg | Kräm med rost som enda accent | Fält i sol, mossa, trumskinn och jord ur bilderna |
| Bilder | Valv och cirklar, mjuka foton visas i färg | Raka ramar, gråskaletryck på färgfält |
| Datum | Faktarader med tunna linjer | Takten: månadens fredagar, den fjärde fylld |
| Lighthouse mobil: FCP / LCP / CLS | 3,5 s / 3,6 s / 0,033 | 1,1 s / 4,0 s / 0 |
| Typsnittsfiler / vikt / tredjepart | 3 / 55 kB / 2 domäner | 2 / 41 kB / 0 |

Testsidan mättes lokalt (http-server utan komprimering), livesajten på Netlify. LCP-siffran är därför inte helt jämförbar, men den förladdade heroibilden behövs ändå.

## Lighthouse-budget för typsnitten

| | Gryning (live 2026-10-15) | Nytt system | Budget |
|---|---|---|---|
| Typsnittsfiler | 3 (Instrument Serif rak + kursiv, Manrope) | 2 (Anybody, Familjen Grotesk) | högst 2 |
| Typsnittsvikt | 68 kB okomprimerat, 55 kB överfört | 43 kB | högst 60 kB |
| Tredjepartsdomäner | 2 (fonts.googleapis.com, fonts.gstatic.com) | 0 | 0 |
| Render-blockerande CSS från annan domän | ja (Google Fonts-CSS) | nej | nej |

Lighthouse 13.5, mobil med simulerad strypning, soulbeat.se 2026-10-15: prestanda 81, FCP 3,5 s, LCP 3,6 s, CLS 0,033, TBT 0 ms. Budgeten nedan kräver LCP under 2,5 s och CLS under 0,05.

- `design/lighthouserc.json` gäller Lighthouse CI (`npx @lhci/cli autorun --config=design/lighthouserc.json`). Lighthouse 12 och senare har tagit bort `--budget-path`, så det här är formatet som fungerar i dag.
- `design/budget.json` är samma budget i det äldre formatet, för `npx lighthouse@11 https://soulbeat.se/ --budget-path=design/budget.json`.
- Regler som håller budgeten: självhosta typsnitten från `/design/fonts/`, förladda bara Anybody, `font-display: swap` på båda, ingen kursiv fil, inga fler vikter eller familjer. Ett nytt tecken som saknas i subseten (t.ex. ett citattecken) kräver ny subset med `pyftsubset`, inte Google Fonts.
- För att hålla CLS nere när typsnittet byts in: ge reservtypsnittet samma bredd med `size-adjust` när sajten byggs om (Arial Narrow för Anybody, Arial för Familjen Grotesk), och mät igen.

## Blindtest: ser SoulBeat AI-gjord ut?

**Testsidan för mobilen:** https://claude.ai/artifact/9XxLohLidc2rvjBJfcVN4r (privat tills du delar den; du kan också visa den från din egen inloggning).

**Material.** Fem eventsajter med samma typ av innehåll (morgondans, levande musik, meditation, Malmö, premiär 27 november) och samma bilder, så att bara designen skiljer. Fyra är byggda av separata Claude-agenter 2026-10-15 med en kort beställning och inga designanvisningar: Daybreak Malmö, Vakna, Rytm & Ro och Morgonpuls. Den femte är testsidan som en annan agent byggde enbart från det här designsystemet. Sajterna har bokstäverna A–E i en ordning som bestämts i förväg; facit ligger nedan, inte på testsidan.

Alla fyra AI-sajterna valde på egen hand krämvit botten, terrakotta, en serif med ett kursivt accentord i rubriken (tre av fyra Fraunces), en versal etikett med bred spärrning och pillerknappar. Det är samma utseende som Gryning. Det är just den likheten testet ska mäta.

**Upplägg (fem personer, ca 3 minuter per person).**

1. Öppna blindtestsidan på mobilen, välj person 1–5 och format Mobil. Varje person får sajterna i en egen ordning (latinsk kvadrat), så ingen sajt gynnas av att komma först.
2. Säg bara: "Du får se fem webbsidor för event, fem sekunder var. Efter varje får du svara på en fråga." Säg inte att en av dem är vår och nämn inte AI före testet.
3. Efter varje sajt: "Hur ser sajten ut att vara gjord, 1 = av en människa, 5 = av en AI?"
4. Efter alla fem: "Vilken skulle du helst gå på?" och "Vilket eventnamn minns du utan att titta?"
5. Sidan visar raden för personen, kopiera den till tabellen nedan. Välj personer som inte jobbar med webb eller design, och som inte har sett soulbeat.se.

**Godkänt** om alla tre stämmer:
- SoulBeat (B) har lägst snitt av de fem på AI-frågan.
- Högst en av fem personer ger B en 4:a eller 5:a.
- Minst tre av fem minns namnet SoulBeat.

**Kontrollrunda (valfri).** Kör samma test med Gryning (soulbeat.se i dag) i stället för testsidan, på fem andra personer. Skillnaden mellan rundorna visar vad designsystemet gör, inte bara vad namnet SoulBeat gör.

**Facit:** A = Rytm & Ro, B = SoulBeat (testsida från designsystemet), C = Daybreak Malmö, D = Morgonpuls, E = Vakna.

| Person | A | B | C | D | E | Helst | Minns |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| Snitt | | | | | | | |

## Öppna frågor till Alexis

1. **Solpuls platt.** Gradienten och den ljusa randen över solen är borttagna, eftersom de är AI-standard (synthwave-solen). Formen och hjärtslaget är kvar. Godkänner du det, eller ska originalet behållas?
2. **Tacktext efter anmälan till nyhetsbrevet.** I dag visas Netlifys egen tacksida. Vill du ha en egen mening, och vad lovar vi i den?
3. **"Redo för både jobbet och helgen"** står kvar i Om-texten och FAQ:n från tiden när det slutade 11. Ska jobbvinkeln vara kvar nu när det slutar 12?
4. **Bara ljust tema på sajten.** Systemet har ett kvällstema, men sajten följer inte telefonens mörka läge. Okej?
5. **Mappen `design/` publiceras** med sajten vid nästa push (Netlify publicerar hela repot). Det är ofarligt, men säg till om den hellre ska ligga utanför.
