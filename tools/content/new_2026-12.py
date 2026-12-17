# Two weeks of new Daily questions (Dec 17-30, 2026) + their schedule pins.
# Run once from the repo root: python3 tools/content/new_2026-12.py
# Idempotent: skips any prompt already in the bank and any date already pinned.
import json

G = {}  # key -> (category, text, answer, note, source, url)
def g(key, cat, text, ans, note, src, url): G[key] = (cat, text, ans, note, src, url)
T = {}  # key -> (category, text, source, url, [ranked "Label|alias"], [unlisted])
def t(key, cat, text, src, url, ranked, unlisted): T[key] = (cat, text, src, url, ranked, unlisted)

# ---------------- guess ----------------
g("banana","Food","On average, what % of a banana is water?",75,"Bananas feel dry next to a watermelon (92%), but they're still three-quarters water.","USDA FoodData Central, Bananas, raw: 74.9 g water per 100 g","https://fdc.nal.usda.gov/food-details/173944/nutrients")
g("passerine","Animals","What % of the world's bird species are perching birds (sparrows, crows, finches and their relatives)?",60,"About 6,600 of 11,000 species — the biggest order of birds by far.","Birds of the World Checklist (2024) via Guinness World Records: 6,595 of 11,017 bird species are passerines","https://www.guinnessworldrecords.com/world-records/760116-largest-order-of-birds")
g("spam","Tech","About what % of all emails sent worldwide are spam?",45,"Nearly half of all email traffic is junk.","Kaspersky, Spam and phishing in 2025: spam was 44.99% of all emails","https://securelist.com/spam-and-phishing-report-2025/118785/")
g("myopia","Health","About what % of the world's people are nearsighted?",34,"Researchers expect it to reach about half the world by 2050.","Holden et al., Ophthalmology 2016: an estimated 34% of the world was myopic in 2020","https://pubmed.ncbi.nlm.nih.gov/26875007/")
g("meta","Business","What % of Meta's 2025 revenue came from ads?",98,"About $196 billion of $201 billion — Facebook, Instagram and WhatsApp are almost entirely an ad business.","Meta, Q4 and full-year 2025 results: advertising $196.18B of $200.97B total revenue","https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx")

g("coke","Food","About what % of a regular Coca-Cola is sugar?",11,"A 12 oz can has 39 grams — close to 10 teaspoons.","Coca-Cola US: 39 g sugar per 12 fl oz (355 ml) can, about 11 g per 100 ml","https://www.coca-cola.com/us/en/about-us/faq/how-much-sugar-is-in-coca-cola")
g("nbaft","Sports","In the 2024-25 NBA season, what % of free throws went in?",78,"League-wide .780 — one of the best free-throw seasons ever.","Basketball-Reference, 2024-25 NBA season summary: FT% .780","https://www.basketball-reference.com/leagues/NBA_2025.html")
g("reddwarf","Space","About what % of the stars in our galaxy are red dwarfs?",75,"Not one red dwarf is bright enough to see with the naked eye.","NASA: red dwarfs make up about three-quarters of all stars in the Milky Way","https://science.nasa.gov/universe/exoplanets/small-stars-are-a-big-deal")
g("fastfood","Food","According to the CDC, what % of US adults eat fast food on any given day?",37,"Adults in their 20s and 30s are the biggest eaters — about 45% on a given day.","CDC NCHS Data Brief 322: 36.6% of US adults ate fast food on a given day (2013-2016)","https://www.cdc.gov/nchs/products/databriefs/db322.htm")
g("bees","Animals","What % of the world's bee species live alone instead of in a hive?",90,"Most nest in the ground or in hollow stems — and many rarely sting.","Xerces Society / NDSU Extension: more than 90% of the world's ~20,000 bee species are solitary","https://xerces.org/endangered-species/wild-bees")

g("ringfire","Geography","What % of the world's largest earthquakes happen along the Pacific \"Ring of Fire\"?",81,"The ring traces the edges of the Pacific plate, around 40,000 km of trenches and volcanoes.","USGS, Where do earthquakes occur?: about 81% of the world's largest earthquakes occur along the circum-Pacific belt","https://www.usgs.gov/faqs/where-do-earthquakes-occur")
g("nike","Clothes","What % of Nike Brand's sales come from shoes?",66,"Footwear is about two-thirds; clothing and equipment make up the rest.","Nike FY2025 Form 10-K: Nike Brand footwear revenue about 66% of Nike Brand revenue","https://www.sec.gov/Archives/edgar/data/320187/000032018725000047/nke-20250531.htm")
g("eplDraw","Sports","In the 2024-25 Premier League season, what % of matches ended in a draw?",24,"93 of the 380 games finished level.","Premier League 2024-25 results: 93 draws in 380 matches","https://en.wikipedia.org/wiki/2024%E2%80%9325_Premier_League")
g("foodwater","Health","On average, what % of the water you take in each day comes from food, not drinks?",20,"Cucumbers, lettuce and watermelon are more than 90% water.","Mayo Clinic, Water: how much should you drink every day? — food provides about 20% of daily fluid intake","https://www.mayoclinic.org/healthy-lifestyle/nutrition-and-healthy-eating/in-depth/water/art-20044256")
g("piano","Music","What % of the 88 keys on a standard piano are black keys?",41,"36 black keys and 52 white ones.","Standard 88-key piano: 36 black keys, 52 white keys","https://www.classicfm.com/discover-music/instruments/piano/why-pianos-have-88-keys/")

g("snickers","Food","About what % of a Snickers bar is sugar?",53,"28 grams of sugar in a 52.7-gram bar.","Snickers (US) nutrition label: 28 g sugars per 52.7 g bar","https://world.openfoodfacts.org/product/0040000424314/snickers-regular")
g("monarchy","World","What % of the world's countries have a king, queen or other monarch as head of state?",22,"43 countries — and 15 of them share the same king, Charles III.","List of current monarchies: 43 of 195 sovereign states","https://en.wikipedia.org/wiki/List_of_current_monarchies")
g("nflfav","Sports","In the NFL, what % of games are won by the betting favorite?",66,"About two out of three — which is why upsets feel so big.","Pinnacle, How often do favorites win?: NFL favorites won 66.2% of games","https://www.pinnacle.com/betting-resources/en/educational/how-often-do-favorites-win-in-the-nfl-nba-nhl-and-mlb?page=1")
g("snakes","Animals","What % of all reptile species are snakes?",33,"Lizards are the biggest group — nearly 60% of reptiles.","Reptile Database (Oct 2026): 12,687 reptile species; about 4,250 snakes","https://www.reptile-database.com/db-info/news.html")
g("bitcoin","Tech","By the end of 2026, what % of all the Bitcoin that will ever exist has been mined?",96,"About 20.1 million of 21 million coins — the last one won't be mined until around 2140.","The Block: about 95-96% of Bitcoin's 21 million cap has been mined","https://www.theblock.co/post/379061/bitcoins-mined-supply-95-per-cent-21-million-cap-more-century-issuance-left")

g("sp10","Stocks","Since the late 1920s, what has the S&P 500's average yearly return been, compounded, in %?",10,"Dividends included. At 10% a year, money doubles about every 7 years.","Motley Fool Research, S&P 500 annual returns: about 10% compounded annual return since 1928","https://www.fool.com/research/sp-500-annual-returns/")
g("brain","Health","What % of your brain do you actually use?",100,"The \"10% of your brain\" idea is a myth — scans show every region gets used.","Scientific American, Do people only use 10 percent of their brains?","https://www.scientificamerican.com/article/do-people-only-use-10-percent-of-their-brains/")
g("usparis","Sports","What % of all the medals at the Paris 2024 Olympics went to the US?",12,"126 medals out of 1,044 — the most of any country.","Paris 2024 medal table: United States 126 of 1,044 medals","https://www.npr.org/2024/08/11/nx-s1-5071150/paris-olympics-medal-total-us-gold")
g("africa","World","What % of the world's 195 countries are in Africa?",28,"54 countries — more than any other continent.","54 African countries of 195 recognised countries","https://worldometers.info/geography/how-many-countries-in-africa/")
g("gold18","Science","What % of an 18-karat gold ring is pure gold?",75,"18 of 24 parts — that's why it's stamped \"750\".","Assay Office: 18 carat gold is 750 parts per thousand gold","https://www.theassayoffice.co.uk/our-services/hallmarking/gold-assay-and-hallmarking/")

g("bigmac","Food","About what % of a Big Mac's calories come from fat?",53,"34 grams of fat — about 306 of its 580 calories.","McDonald's US, Big Mac nutrition: 580 calories, 34 g fat","https://www.mcdonalds.com/us/en-us/product/big-mac.html")
g("iucn","Animals","Of all the species checked for the IUCN Red List, what % are threatened with extinction?",28,"More than 49,000 species — and the list grows every year.","IUCN Red List update (July 2026): 49,505 of 175,909 assessed species are threatened","https://iucn.org/press-release/202607/desert-frog-deep-sea-molluscs-remarkable-species-risk-iucn-red-list")
g("clothwear","Clothes","From 2000 to 2015, by what % did the number of times a piece of clothing gets worn before it's thrown out drop?",36,"Clothing production roughly doubled over the same years.","Ellen MacArthur Foundation, A New Textiles Economy (2017): average times a garment is worn fell 36%","https://www.ellenmacarthurfoundation.org/a-new-textiles-economy")
g("passport","Travel","About what % of Americans have a valid passport?",50,"In 1990 it was only about 5%.","ShareAmerica (US State Dept), 2026: about half of Americans hold a valid passport","https://share.america.gov/us-passports-through-250-years/")
g("nflplay","Sports","In a typical 3-hour NFL broadcast, what % of the time is the ball actually in play?",6,"About 11 minutes of action. Players standing around takes about an hour.","Wall Street Journal study (2010): about 11 minutes of action in a typical broadcast","https://www.foxsports.com/stories/nfl/football-games-have-11-minutes-of-action")

g("mobvideo","Tech","What % of all mobile data used worldwide is video?",75,"Short videos and streaming eat most of your data plan.","Ericsson Mobility Report 2025: video is about three-quarters of mobile data traffic","https://www.ericsson.com/en/reports-and-papers/mobility-report/dataforecasts/mobile-traffic-update")
g("muscle","Health","In an average adult man, what % of body weight is skeletal muscle?",38,"For women it's about 31%.","Janssen et al., J Appl Physiol 2000: skeletal muscle 38.4% of body mass in men, 30.6% in women","https://pubmed.ncbi.nlm.nih.gov/10904038/")
g("nba3","Sports","In the 2024-25 NBA season, what % of all shots were 3-pointers?",42,"About 37.6 threes a game — in 1980 it was under 3.","Basketball-Reference, NBA league averages 2024-25: 37.6 3PA of 89.2 FGA","https://www.basketball-reference.com/leagues/NBA_stats_per_game.html")
g("spiva","Stocks","Over 15 years, what % of US large-company stock funds did worse than the S&P 500?",90,"That's why so many people just buy an index fund.","S&P Dow Jones Indices, SPIVA U.S. Scorecard: about 90% of large-cap funds underperformed over 15 years","https://www.spglobal.com/spdji/en/research-insights/spiva/")
g("redflag","World","What % of the world's national flags have red in them?",74,"Red is the most common flag colour, then white and blue.","Guinness World Records: red appears on 74% of national flags","https://www.guinnessworldrecords.com/world-records/450711-most-commonly-used-colour-in-national-flags")

g("chips","Food","About what % of a plain salted potato chip is fat?",35,"About 10 grams of fat in a 1-ounce bag.","USDA, potato chips, plain, salted: 34 g fat per 100 g; Lay's Classic: 10 g fat per 28 g","https://www.kroger.com/p/lay-s-classic-potato-chips/0002840034420")
g("moons","Space","What % of the planets in our Solar System have at least one moon?",75,"Only Mercury and Venus have none. Saturn has more than 270.","NASA Space Place: Mercury and Venus have no moons","https://spaceplace.nasa.gov/how-many-moons")
g("imports","Clothes","What % of the clothes and shoes bought in the US are imported?",97,"Almost everything in an American closet was made somewhere else.","American Apparel & Footwear Association: about 97% of apparel and footwear sold in the US is imported","https://www.aafaglobal.org/")
g("mammals","Animals","According to the IUCN, what % of mammal species are threatened with extinction?",26,"Amphibians have it worst: about 41% are threatened.","IUCN Red List (2026-1): 26% of mammal species threatened","https://www.iucnredlist.org/")
g("monopoly","Games","On a Monopoly board, what % of the 40 spaces can you buy?",70,"28 of them: 22 streets, 4 railroads and 2 utilities.","Standard Monopoly board: 28 of 40 spaces are purchasable","https://simple.wikipedia.org/wiki/Monopoly_(game)")

g("xmastree","Holidays","Among US homes that put up a Christmas tree, about what % use an artificial one?",80,"That share has stayed around 80% for about 15 years.","American Christmas Tree Association / Ipsos (2025), reported by AP: about 80% of tree-displaying households use artificial","https://christmastreeassociation.org/press-releases/survey-finds-artificial-christmas-trees-continue-to-dominate-us-holiday-dcor")
g("rem","Health","On average, about what % of an adult's sleep is REM (dreaming) sleep?",22,"REM periods get longer as the night goes on, so most dreaming happens toward morning.","NIH / NCBI Bookshelf, Sleep Disorders and Sleep Deprivation: REM is 20-25% of adult sleep","https://www.ncbi.nlm.nih.gov/books/NBK19956/")
g("millionaire","Money","About what % of the world's adults are US-dollar millionaires?",1,"About 60 million people.","UBS Global Wealth Report 2025: about 60 million millionaires, about 1% of adults","https://www.ubs.com/global/en/wealthmanagement/insights/global-wealth-report.html")
g("trees","Nature","Since humans began farming, about what % of the world's trees have been cut down?",46,"About 3 trillion trees are still standing — roughly 400 per person.","Crowther et al., Nature 2015: tree numbers have fallen about 46% since the start of human civilization","https://pubmed.ncbi.nlm.nih.gov/26331545/")
g("planeseats","Travel","In 2025, what % of airline seats worldwide were filled?",84,"A record — that's why the middle seat is rarely empty.","IATA, 2025 full-year passenger results: load factor 83.6%","https://www.iata.org/en/pressroom/2026-releases/2026-01-29-02")

g("alphabet","Business","What % of Alphabet's (Google's parent company) 2025 revenue came from ads?",73,"Google Cloud is the fastest-growing part of the rest.","Alphabet FY2025 Form 10-K: advertising about 73% of total revenue","https://abc.xyz/investor/")
g("nbahome","Sports","In the NBA, what % of games does the home team win?",54,"Home-court advantage has shrunk — it was over 60% in the 1980s.","2024-25 NBA season: home teams won 54.4% of games","https://athlonsports.com/nba/storylines-from-2024-25-season-carry-into-2025-26")
g("evstock","Tech","What % of all cars on the world's roads are electric or plug-in hybrid?",5,"Even though about 1 in 4 new cars sold is now electric, old cars take years to replace.","IEA, Global EV Outlook 2026: about 5% of the global car stock at the end of 2025","https://www.iea.org/reports/global-ev-outlook-2026/executive-summary")
g("pets","Animals","According to the pet industry's national survey, what % of US households have a pet?",71,"Dogs are the most common, in about half of US homes.","American Pet Products Association, National Pet Owners Survey 2025: 94 million households (71%)","https://americanpetproducts.org/industry-trends-and-stats")
g("wiki","Tech","What % of all Wikipedia articles are in English?",11,"About 7 million of roughly 68 million articles, across more than 300 languages.","Wikimedia Meta-Wiki, List of Wikipedias: English ~7.2M of ~68M articles","https://meta.wikimedia.org/wiki/List_of_Wikipedias")

g("lettere","Culture","About what % of the letters in typical English text are the letter E?",13,"About 1 in every 8 letters — that's why E is worth just 1 point in Scrabble.","Letter frequency (Lewand): E = 12.7% of letters in English text","https://en.wikipedia.org/wiki/Letter_frequency")
g("mcfranchise","Business","About what % of McDonald's restaurants are owned and run by franchisees, not the company?",95,"McDonald's makes much of its money as a landlord, owning the land under many of its restaurants.","McDonald's 2024 Form 10-K: about 95% of 43,477 restaurants are franchised","https://www.sec.gov/Archives/edgar/data/63908/000006390825000012/mcd-20241231.htm")
g("incisors","Health","An adult has 32 teeth. What % of them are incisors (the flat front teeth)?",25,"8 incisors, 4 canines, 8 premolars and 12 molars.","Cleveland Clinic, Teeth: adults have 8 incisors of 32 teeth","https://my.clevelandclinic.org/health/body/24655-teeth")
g("starbucks","Business","About what % of orders at Starbucks' US company-run stores are placed ahead in the app?",33,"About one in three drinks is ordered before you walk in.","Starbucks Q4 FY2026 results: Mobile Order & Pay about one-third of US company-operated transactions","https://investor.starbucks.com/")
g("amazon3p","Business","What % of the items sold on Amazon come from independent sellers, not Amazon itself?",61,"Millions of small businesses sell through Amazon's store.","Amazon quarterly results (Q3 2026): third-party sellers 61% of paid units","https://ir.aboutamazon.com/")

g("facecards","Games","In a standard 52-card deck, what % of the cards are face cards (jacks, queens and kings)?",23,"12 of 52. The king of hearts is the only king without a moustache.","Standard 52-card deck: 12 face cards","https://en.wikipedia.org/wiki/Standard_52-card_deck")
g("coffee","Food","What % of US adults drank coffee in the past day?",66,"Coffee beats bottled water as Americans' most-drunk beverage.","National Coffee Association, National Coffee Data Trends 2025: 66% of US adults drank coffee in the past day","https://ncausa.org/Newsroom/Grounds-for-celebration-Americans-remain-committed-to-coffee")
g("eplplay","Sports","In an average Premier League match (stoppage time included), what % of the time is the ball in play?",57,"About 57 minutes of actual football out of nearly 100.","Premier League 2024-25: average match 99:56, ball in play 57:05","https://www.premierleague.com/news/4271974")
g("polyester","Clothes","About what % of all clothing fibre made worldwide is polyester?",59,"Polyester is a plastic — the same PET used in drink bottles.","Textile Exchange, Materials Market Report 2025: polyester 59% of global fibre production","https://textileexchange.org/knowledge-center/reports/materials-market-report-2025/")
g("metals","Science","About what % of the 118 known elements are metals?",80,"About 95 of them. Only about 17 are clear non-metals.","Wikipedia, Metal: about 95 of the 118 elements are metals","https://en.wikipedia.org/wiki/Metal")

g("pawns","Games","At the start of a chess game, what % of the pieces on the board are pawns?",50,"16 of 32. A pawn that reaches the far side can become a queen.","Standard chess setup: 16 pawns of 32 pieces","https://en.wikipedia.org/wiki/Chess")
g("bats","Animals","About what % of all mammal species are bats?",20,"Only rodents have more species — and bats are the only mammals that truly fly.","USGS: bats make up about one-fifth of all mammal species","https://www.usgs.gov/programs/species-management-research-program/science/species-we-study-bats")
g("eggshell","Food","In an average chicken egg, about what % of the weight is the shell?",11,"A shell has thousands of tiny pores so a chick can breathe.","University of Illinois Extension, Egg structure: shell 11%, white 58%, yolk 31%","https://extension.illinois.edu/eggs-structure")
g("tesla","Business","About what % of Tesla's 2025 revenue came from its car business?",73,"2025 was Tesla's first-ever yearly revenue drop, while its energy business grew 27%.","Tesla FY2025: automotive revenue $69.5B of $94.8B total (cars, leasing and regulatory credits)","https://www.electrive.com/2026/01/29/double-digit-revenue-decline-teslas-automotive-business-contracts")
g("dollar","Money","What % of the US dollar's buying power has been lost since 1913?",97,"A 1913 dollar would be worth about $32 today.","BLS CPI: 9.9 in 1913 vs about 322 in 2025","https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-")

g("nbanever","Sports","What % of the 30 NBA teams have never won a championship?",33,"10 teams — the Phoenix Suns have lost the Finals three times.","ESPN: 10 NBA franchises have never won a title (Nets, Hornets, Pacers, Clippers, Grizzlies, Timberwolves, Pelicans, Magic, Suns, Jazz)","https://www.espn.co.uk/nba/story/_/id/44333171/which-nba-teams-never-won-championship")
g("blood","Health","On average, about what % of an adult's body weight is blood?",7,"About 5 litres, pumped around the whole body roughly once a minute.","Healthline: blood is about 7% of body weight","https://www.healthline.com/health/how-much-blood-in-human-body")
g("koala","Animals","A koala sleeps about 20 hours a day. About what % of the day is that?",83,"Eucalyptus leaves give so little energy that koalas sleep to save it.","National Geographic, Koala: sleeps 18-22 hours a day","https://www.nationalgeographic.com/animals/mammals/facts/koala")
g("darkenergy","Space","According to the Planck space mission, about what % of the universe is dark energy?",68,"Everything we can see — stars, planets, people — is only about 5%.","NASA/JPL, Planck results: 68.3% dark energy, 26.8% dark matter, 4.9% normal matter","https://www.jpl.nasa.gov/images/pia16878-refining-the-ingredients-of-our-universe/")
g("spup","Stocks","Since 1928, in what % of years has the S&P 500 ended the year higher?",73,"72 of 98 years — but a truly \"average\" year is rare.","A Wealth of Common Sense: the S&P 500 was up in 72 of 98 years, 1928-2025","https://awealthofcommonsense.com/2026/07/the-ups-and-the-downs-of-the-stock-market/")

# ---------------- text ----------------
t("vgame","Gaming","Name the #1 best-selling single video game of all time.","Wikipedia, List of best-selling video games (late 2026): Minecraft 425M+, GTA V ~235M, Tetris (EA) 100M, Red Dead Redemption 2 85M+…","https://en.wikipedia.org/wiki/List_of_best-selling_video_games",
 ["Minecraft","Grand Theft Auto V|GTA 5|GTA V|GTA|Grand Theft Auto 5|Grand Theft Auto","Tetris","Red Dead Redemption 2|RDR2|Red Dead|Red Dead 2","Wii Sports","Mario Kart 8 Deluxe|Mario Kart 8|Mario Kart|MK8","PUBG: Battlegrounds|PUBG|PlayerUnknown's Battlegrounds","Terraria","The Elder Scrolls V: Skyrim|Skyrim","The Witcher 3: Wild Hunt|Witcher 3|The Witcher","Super Mario Bros.|Super Mario Bros|Super Mario","Human: Fall Flat|Human Fall Flat"],
 ["Fortnite","Pokémon Red and Blue","Call of Duty","Animal Crossing: New Horizons","Elden Ring"])
t("team","Sports","Name the #1 most valuable sports team in the world (Forbes).","Forbes, World's most valuable sports teams (Dec 2025): Cowboys $13.0B, Warriors $11.0B, Rams $10.5B, Giants $10.1B, Lakers $10.0B…","https://en.wikipedia.org/wiki/Forbes_list_of_the_most_valuable_sports_teams",
 ["Dallas Cowboys|Cowboys|Dallas","Golden State Warriors|Warriors|Golden State","Los Angeles Rams|Rams|LA Rams","New York Giants|Giants|NY Giants","Los Angeles Lakers|Lakers|LA Lakers","New York Knicks|Knicks","New England Patriots|Patriots|Pats","San Francisco 49ers|49ers|Niners","Philadelphia Eagles|Eagles","Chicago Bears|Bears","New York Yankees|Yankees","New York Jets|Jets"],
 ["Real Madrid","Manchester United","Barcelona","Boston Celtics","Los Angeles Dodgers"])
t("carcolor","Cars","Name the #1 most popular car color in the world.","Axalta Global Automotive Color Popularity Report (Dec 2025): white 29%, black 23%, gray 22%, silver 7%, blue 6%…","https://www.axalta.com/au/en_GB/newsroom/news-releases/axalta-releases-73rd-global-automotive-colour-popularity-report-.html",
 ["White","Black","Gray|Grey","Silver","Blue","Red","Brown|Beige|Brown/Beige","Green","Yellow|Gold|Yellow/Gold"],
 ["Pink","Purple","Orange","Turquoise","Champagne"])
t("nfxfilm","Movies","Name the #1 most-watched Netflix movie ever.","Netflix Tudum, Most Popular films (views in first 91 days): KPop Demon Hunters 325.1M, Red Notice 230.9M, Carry-On 172.1M, Don't Look Up 171.4M…","https://www.netflix.com/tudum/top10/most-popular",
 ["KPop Demon Hunters|K-Pop Demon Hunters|KPDH|Kpop Demon Hunter","Red Notice","Carry-On|Carry On","Don't Look Up|Dont Look Up","The Adam Project|Adam Project","Bird Box","Back in Action","Swapped","Leave the World Behind","War Machine"],
 ["The Irishman","Extraction","The Gray Man","Glass Onion","Damsel"])
t("ffchain","Food","Name the #1 fast-food chain with the most US locations.","QSR 50 (2026), US units at year-end 2025: Subway 18,773, Starbucks 16,860, McDonald's 13,706, Dunkin' 9,999, Taco Bell 7,784…","https://www.qsrmagazine.com/story/qsr-50-2026-top-50-fast-food-chains-ranked-by-sales/",
 ["Subway","Starbucks","McDonald's|McDonalds|Mickey D's|McD's","Dunkin'|Dunkin|Dunkin Donuts","Taco Bell","Domino's|Dominos|Domino's Pizza","Burger King|BK","Pizza Hut","Wendy's|Wendys","Little Caesars|Little Caesar's","Dairy Queen|DQ","Chipotle","KFC|Kentucky Fried Chicken","Sonic|Sonic Drive-In","Papa Johns|Papa John's","Chick-fil-A|Chick fil A|Chickfila","Arby's|Arbys","Jersey Mike's|Jersey Mikes","Popeyes|Popeye's","Jimmy John's|Jimmy Johns"],
 ["In-N-Out","Five Guys","Whataburger","Jack in the Box","Panera Bread"])
t("grammy","Music","Name the #1 artist with the most Grammy wins ever.","Recording Academy tallies after the 2026 Grammys: Beyoncé 35, Georg Solti 31, Chick Corea 29, Quincy Jones 28…","https://www.grammy.com/",
 ["Beyoncé|Beyonce","Georg Solti|Solti","Chick Corea|Corea","Quincy Jones","Alison Krauss|Krauss","Kendrick Lamar|Kendrick","John Williams","Pierre Boulez|Boulez","Vladimir Horowitz|Horowitz","Jay-Z|Jay Z","Stevie Wonder","Kanye West|Ye|Kanye","Vince Gill","U2"],
 ["Taylor Swift","Michael Jackson","Adele","Bruno Mars","Billie Eilish"])
t("social","Tech","Name the #1 social media platform with the most monthly active users.","Company-reported monthly active users (DataReportal Digital 2026): Facebook ~3.07B, WhatsApp 3B+, Instagram 3B, YouTube ~2.5B+, TikTok…","https://datareportal.com/social-media-users",
 ["Facebook|FB","WhatsApp","Instagram|IG|Insta","YouTube","TikTok","WeChat|Weixin","Telegram","Facebook Messenger|Messenger","Snapchat|Snap","Douyin","Kuaishou","Pinterest","X|Twitter"],
 ["LinkedIn","Reddit","Threads","Discord","BeReal"])
t("icecream","Food","Name the #1 favorite ice cream flavor in America (2026 survey).","IDFA National Ice Cream Trends Survey (April 2026): chocolate 38%, butter pecan 27%, then vanilla…","https://www.idfa.org/news/chocolate-returns-to-the-top-as-americas-favorite-flavor-according-to-idfas-national-ice-cream-trends-survey",
 ["Chocolate","Butter Pecan|Buttered Pecan","Vanilla","Cookies and Cream|Cookies 'n' Cream|Cookies n Cream|Oreo","Caramel|Salted Caramel","Brownie","Chocolate Chip","Cookie Dough|Chocolate Chip Cookie Dough","Birthday Cake|Cake Batter","Mint Chocolate Chip|Mint Chip|Mint"],
 ["Strawberry","Rocky Road","Neapolitan","Pistachio","Coffee"])
t("winter","Sports","Name the #1 country with the most Winter Olympic medals of all time.","All-time Winter Olympic medal table (through Milano Cortina 2026): Norway 447, USA 363, Germany 294, Austria 268, Canada 242…","https://www.topendsports.com/events/winter/medal-tally/all-time.htm",
 ["Norway","United States|USA|US|U.S.|America|Team USA","Germany","Austria","Canada","Soviet Union|USSR","Sweden","Switzerland","Finland","Italy","Russia|ROC|Russian Olympic Committee","Netherlands|Holland","France","East Germany|GDR","Japan","China","South Korea|Korea"],
 ["Great Britain","UK","Australia","Jamaica","Brazil"])
t("youtube","Pop culture","Name the #1 most-viewed video on YouTube.","Most-viewed YouTube videos (Dec 2026): Baby Shark Dance 17.7B, Wheels on the Bus (CoComelon) ~9.7B, Despacito 9.2B, Bath Song ~7.6B…","https://en.wikipedia.org/wiki/List_of_most-viewed_YouTube_videos",
 ["Baby Shark Dance|Baby Shark|Pinkfong","Wheels on the Bus|Wheels on the Bus CoComelon","Despacito","Bath Song","Johny Johny Yes Papa|Johnny Johnny Yes Papa","See You Again","Phonics Song with Two Words|Phonics Song","Shape of You","Learning Colors – Colorful Eggs on a Farm|Colorful Eggs|Learning Colors","Gangnam Style","Uptown Funk"],
 ["Charlie Bit My Finger","Me at the zoo","Hello","Friday","MrBeast"])
t("carbrand","Cars","Name the #1 best-selling car brand in the world in 2025.","Focus2move, World car brands ranking 2025: Toyota 10.6% share, Volkswagen 5.5%, Ford 4.4%…","https://www.focus2move.com/world-cars-brand-ranking-2025/",
 ["Toyota","Volkswagen|VW","Ford","Hyundai","BYD","Honda","Nissan","Kia","Chevrolet|Chevy","Geely"],
 ["Tesla","Mercedes-Benz","Mercedes","BMW","Lexus"])
t("books","Culture","Name the #1 best-selling book series of all time.","Best-selling book series (publisher figures): Harry Potter 600M+, Goosebumps 400M+, Diary of a Wimpy Kid ~300M, Perry Mason ~300M, Berenstain Bears ~260M…","https://en.wikipedia.org/wiki/List_of_best-selling_books",
 ["Harry Potter","Goosebumps","Diary of a Wimpy Kid|Wimpy Kid","Perry Mason","The Berenstain Bears|Berenstain Bears|Berenstein Bears","Choose Your Own Adventure","Sweet Valley High"],
 ["The Lord of the Rings","The Hunger Games","Percy Jackson","Dog Man","A Song of Ice and Fire"])
t("xmassong","Holidays","Name the #1 most-streamed Christmas song on Spotify.","Spotify all-time streams (Nov 2026): All I Want for Christmas Is You 2.57B, Last Christmas 2.29B, Santa Tell Me 1.55B, Snowman 1.54B…","https://newsroom.spotify.com/2026-10-01/holiday-listening-trends/",
 ["All I Want for Christmas Is You|All I Want for Christmas|AIWFCIY","Last Christmas","Santa Tell Me","Snowman","Jingle Bell Rock","Rockin' Around the Christmas Tree|Rocking Around the Christmas Tree|Rockin Around the Christmas Tree","It's Beginning to Look a Lot Like Christmas|Beginning to Look a Lot Like Christmas","It's the Most Wonderful Time of the Year|Most Wonderful Time of the Year","Mistletoe","Underneath the Tree"],
 ["Jingle Bells","Silent Night","White Christmas","Santa Baby","Frosty the Snowman"])
t("usvehicle","Cars","Name the #1 best-selling vehicle in the US in 2025.","CarPro, Top 25 best-selling vehicles of 2025: Ford F-Series 828,000, Chevy Silverado 558,709, Toyota RAV4 479,288, Honda CR-V 403,768…","https://www.carpro.com/blog/top-25-best-selling-models-of-2025",
 ["Ford F-Series|F-150|F150|Ford F-150|F-Series|Ford F150","Chevrolet Silverado|Silverado|Chevy Silverado","Toyota RAV4|RAV4","Honda CR-V|CRV|Honda CRV","Ram Pickup|Ram|Ram 1500|Dodge Ram","GMC Sierra|Sierra","Tesla Model Y|Model Y","Toyota Camry|Camry","Toyota Tacoma|Tacoma","Chevrolet Equinox|Equinox|Chevy Equinox","Toyota Corolla|Corolla","Honda Civic|Civic","Hyundai Tucson|Tucson","Ford Explorer|Explorer","Nissan Rogue|Rogue","Jeep Grand Cherokee|Grand Cherokee","Chevrolet Trax|Trax","Subaru Crosstrek|Crosstrek","Kia Sportage|Sportage","Subaru Forester|Forester"],
 ["Toyota Highlander","Honda Accord","Chevy Tahoe","Ford Bronco","Jeep Cherokee"])
t("xmasmovie","Holidays","Name the #1 highest-grossing Christmas movie of all time.","Worldwide box office: The Grinch (2018) ~$540M, Home Alone ~$477M, Alvin and the Chipmunks ~$365M, Home Alone 2 ~$359M, How the Grinch Stole Christmas (2000) ~$345M…","https://en.wikipedia.org/wiki/List_of_highest-grossing_Christmas_films",
 ["The Grinch|Grinch|Dr. Seuss' The Grinch|The Grinch 2018","Home Alone","Alvin and the Chipmunks","Home Alone 2: Lost in New York|Home Alone 2","How the Grinch Stole Christmas|Jim Carrey Grinch","A Christmas Carol|Disney's A Christmas Carol","The Polar Express|Polar Express","Love Actually","Elf"],
 ["It's a Wonderful Life","The Nightmare Before Christmas","Klaus","Jingle All the Way","National Lampoon's Christmas Vacation"])
t("bigcat","Animals","Name the #1 largest species of wild cat.","Wikipedia, List of largest cats (typical adult weight): tiger ~173 kg, lion ~146 kg, jaguar ~86 kg…","https://en.wikipedia.org/wiki/List_of_largest_cats",
 ["Tiger|Siberian tiger|Bengal tiger|Amur tiger","Lion","Jaguar","Cougar|Puma|Mountain lion","Leopard","Cheetah","Snow leopard","Eurasian lynx|Lynx","Clouded leopard","Ocelot"],
 ["Liger","Panther","Bobcat","Smilodon","House cat"])
t("richest","Money","Name the #1 richest person in the world (Forbes 2026 list).","Forbes World's Billionaires 2026 (March): Elon Musk $839B, Larry Page $257B, Sergey Brin $237B, Jeff Bezos $224B, Mark Zuckerberg $222B…","https://www.forbes.com/sites/chasewithorn/2026/03/10/forbes-worlds-billionaires-list-2026-the-top-200/",
 ["Elon Musk|Musk|Elon","Larry Page|Page","Sergey Brin|Brin","Jeff Bezos|Bezos","Mark Zuckerberg|Zuckerberg|Zuck","Larry Ellison|Ellison","Bernard Arnault|Arnault","Jensen Huang|Huang","Warren Buffett|Buffett|Warren Buffet","Amancio Ortega|Ortega","Rob Walton","Jim Walton","Michael Dell|Dell","Alice Walton","Steve Ballmer|Ballmer","Carlos Slim|Slim","Changpeng Zhao|CZ","Michael Bloomberg|Bloomberg","Bill Gates|Gates","Françoise Bettencourt Meyers|Bettencourt Meyers|Bettencourt"],
 ["Mukesh Ambani","Gautam Adani","Sam Altman","Oprah Winfrey","Taylor Swift"])
t("deadly","Animals","Name the #1 deadliest animal to humans.","Our World in Data, deadliest animals (deaths per year): mosquitoes ~760,000, humans ~600,000, snakes ~100,000, dogs ~40,000…","https://archive.ourworldindata.org/20260309-000239/deadliest-animals.html",
 ["Mosquito|Mosquitoes","Humans|Human|People","Snakes|Snake","Dogs|Dog","Freshwater snails|Snail|Snails","Kissing bugs|Assassin bug|Assassin bugs|Kissing bug","Sandflies|Sandfly|Sand fly","Roundworms|Roundworm|Ascaris","Scorpions|Scorpion","Tapeworms|Tapeworm","Tsetse fly|Tsetse flies|Tsetse","Elephants|Elephant","Crocodiles|Crocodile|Croc","Hippopotamus|Hippo|Hippos","Bears|Bear","Sharks|Shark"],
 ["Lions","Wolves","Jellyfish","Spiders","Box jellyfish"])
t("city","Travel","Name the #1 most-visited city in the world by international visitors.","Euromonitor, Top 100 City Destinations (Dec 2025): Bangkok 30.3M, Hong Kong 23.2M, London 22.7M, Macao 20.4M, Istanbul 19.7M…","https://www.euromonitor.com/newsroom/press-releases/december-2025/euromonitor-international-unveils-worlds-top-100-city-destinations-for-2025",
 ["Bangkok","Hong Kong","London","Macao|Macau","Istanbul","Dubai","Mecca|Makkah","Antalya","Paris","Kuala Lumpur|KL"],
 ["New York","NYC","Tokyo","Rome","Singapore","Las Vegas"])
t("console","Gaming","Name the #1 best-selling video game console of all time.","Sony / Nintendo sales figures (late 2026): PlayStation 2 160M+, Nintendo Switch 157.2M, Nintendo DS 154.0M, Game Boy 118.7M, PS4 117.2M…","https://en.wikipedia.org/wiki/List_of_best-selling_game_consoles",
 ["PlayStation 2|PS2","Nintendo Switch|Switch|Switch 1","Nintendo DS|DS|NDS","Game Boy|Game Boy Color|GB|GBC","PlayStation 4|PS4","PlayStation|PS1|PSX|PS One","Wii|Nintendo Wii","PlayStation 5|PS5","PlayStation 3|PS3","Xbox 360|360","Game Boy Advance|GBA","PSP|PlayStation Portable","Nintendo 3DS|3DS","NES|Nintendo Entertainment System|Famicom","Xbox One","SNES|Super Nintendo|Super Famicom"],
 ["Nintendo Switch 2","Switch 2","Nintendo 64","GameCube","Sega Genesis","Xbox Series X"])
t("fruit","Food","Name the #1 most-produced fruit in the world (not counting tomatoes).","FAO production data 2024: bananas 139M tonnes, watermelons 105M, apples 98M, grapes 76M, oranges 67M…","https://www.statista.com/statistics/264001/worldwide-production-of-fruit-by-variety/",
 ["Bananas|Banana","Watermelons|Watermelon","Apples|Apple","Grapes|Grape","Oranges|Orange","Coconuts|Coconut","Mangoes|Mango|Mangos","Mandarins|Mandarin|Tangerine|Tangerines|Clementine|Clementines|Satsuma","Plantains|Plantain","Pineapples|Pineapple"],
 ["Tomato","Tomatoes","Strawberries","Pears","Lemons","Avocados"])
t("spotify","Music","Name the #1 most-streamed artist in Spotify history (according to Spotify).","Spotify's official all-time most-streamed artists (April 2026): Taylor Swift, Bad Bunny, Drake, The Weeknd, Ariana Grande…","https://www.billboard.com/business/streaming/spotify-most-streamed-artists-songs-albums-swift-bad-bunny-1236229726/",
 ["Taylor Swift|Taylor|T Swift","Bad Bunny","Drake","The Weeknd|Weeknd","Ariana Grande|Ariana","Ed Sheeran","Justin Bieber|Bieber","Billie Eilish","Eminem","Kanye West|Ye|Kanye","Travis Scott","BTS","Post Malone","Bruno Mars","J Balvin","Rihanna","Coldplay","Kendrick Lamar","Future","Juice WRLD"],
 ["Michael Jackson","The Beatles","Beyoncé","Arijit Singh","Sabrina Carpenter"])
t("park","Travel","Name the #1 most-visited theme park in the world.","TEA Global Experience Index 2025 (Oct 2026): Magic Kingdom 17.8M, Disneyland 17.4M, Universal Studios Japan 16.0M, Tokyo Disneyland 15.2M…","https://www.fantasylandnews.com/2026/10/27/magic-kingdom-remains-the-worlds-most-visited-theme-park-where-every-disney-park-ranks/",
 ["Magic Kingdom|Disney World|Walt Disney World|Magic Kingdom Park","Disneyland|Disneyland Park|Disneyland Anaheim|Disneyland California","Universal Studios Japan|USJ|Universal Japan","Tokyo Disneyland","Shanghai Disneyland","Chimelong Ocean Kingdom|Chimelong","Tokyo DisneySea|DisneySea","EPCOT|Epcot","Disneyland Paris","Disney's Hollywood Studios|Hollywood Studios","Disney California Adventure|California Adventure|DCA"],
 ["Cedar Point","Six Flags Magic Mountain","Hong Kong Disneyland","Busch Gardens","Epic Universe"])
t("nfxseries","Pop culture","Name the #1 most-watched Netflix series ever (any language).","Netflix Tudum, Most Popular TV (views in first 91 days): Squid Game S1 265.2M, Wednesday S1 252.1M, Adolescence 142.6M, Stranger Things 4 140.7M…","https://www.netflix.com/tudum/top10/most-popular/tv",
 ["Squid Game|Squid Games","Wednesday","Adolescence","Stranger Things","I Will Find You","Dahmer|Monster: The Jeffrey Dahmer Story|Monster","Bridgerton","The Queen's Gambit|Queen's Gambit|Queens Gambit","Money Heist|La Casa de Papel"],
 ["The Crown","Ozark","House of Cards","The Witcher","Black Mirror"])
t("nbatitles","Sports","Name the #1 NBA team with the most championships.","NBA champions history (through 2026): Celtics 18, Lakers 17, Warriors 7, Bulls 6, Spurs 5, Knicks 3…","https://www.nba.com/news/history-nba-champions",
 ["Boston Celtics|Celtics|Boston","Los Angeles Lakers|Lakers|LA Lakers","Golden State Warriors|Warriors|Golden State","Chicago Bulls|Bulls|Chicago","San Antonio Spurs|Spurs|San Antonio","New York Knicks|Knicks|New York","Miami Heat|Heat|Miami","Detroit Pistons|Pistons|Detroit","Philadelphia 76ers|76ers|Sixers|Philadelphia","Oklahoma City Thunder|Thunder|OKC|SuperSonics|Seattle","Milwaukee Bucks|Bucks|Milwaukee","Houston Rockets|Rockets|Houston","Denver Nuggets|Nuggets|Denver","Toronto Raptors|Raptors|Toronto","Cleveland Cavaliers|Cavaliers|Cavs|Cleveland","Dallas Mavericks|Mavericks|Mavs|Dallas","Washington Wizards|Wizards|Bullets|Washington","Portland Trail Blazers|Trail Blazers|Blazers|Portland","Atlanta Hawks|Hawks|Atlanta","Sacramento Kings|Kings|Sacramento"],
 ["Phoenix Suns","Utah Jazz","Indiana Pacers","Brooklyn Nets","LA Clippers"])
t("meat","Food","Name the #1 most-produced meat in the world.","FAO production data: chicken ~126M tonnes, pork ~125M, beef ~69M, sheep ~12M, goat ~7.5M…","https://openknowledge.fao.org/server/api/core/bitstreams/df90e6cf-4178-4361-97d4-5154a9213877/content",
 ["Chicken|Poultry","Pork|Pig|Pig meat|Ham|Bacon","Beef|Cattle|Cow|Steak","Lamb|Mutton|Sheep","Goat|Goat meat","Duck","Buffalo|Water buffalo","Turkey"],
 ["Fish","Venison","Deer","Horse","Rabbit","Camel"])
t("stadium","Sports","Name the #1 largest stadium in the world by seating capacity.","List of stadiums by capacity: Narendra Modi Stadium 132,000, Rungrado May Day Stadium ~114,000, Michigan Stadium 107,601, Beaver Stadium 106,572…","https://en.wikipedia.org/wiki/List_of_stadiums_by_capacity",
 ["Narendra Modi Stadium|Motera|Motera Stadium|Ahmedabad","Rungrado 1st of May Stadium|May Day Stadium|Rungrado|Pyongyang","Michigan Stadium|The Big House|Big House","Beaver Stadium|Penn State","Ohio Stadium|The Horseshoe|Ohio State","Kyle Field|Texas A&M","Tiger Stadium|LSU|Death Valley","Neyland Stadium|Neyland|Tennessee","Darrell K Royal–Texas Memorial Stadium|DKR|Texas Memorial Stadium|Darrell K Royal","Bryant–Denny Stadium|Bryant-Denny|Bryant Denny|Alabama","Melbourne Cricket Ground|MCG"],
 ["Camp Nou","Wembley","Indianapolis Motor Speedway","AT&T Stadium","Maracanã"])
t("weblang","Tech","Name the #1 most-used language for website content.","W3Techs, content languages (Dec 2026): English 49.5%, Spanish 6.0%, German 6.0%, Japanese 4.9%, French 4.6%…","https://w3techs.com/technologies/overview/content_language",
 ["English","Spanish|Español","German|Deutsch","Japanese","French|Français","Portuguese","Russian","Italian","Dutch|Flemish","Polish","Turkish","Indonesian|Bahasa Indonesia","Chinese|Mandarin","Persian|Farsi"],
 ["Hindi","Arabic","Bengali","Korean","Vietnamese"])

# ---------------- days: guess, guess, text, guess, guess, text, finale ----------------
DAYS = [
 ("2026-12-17", ["banana","passerine","vgame","spam","myopia","team","meta"]),
 ("2026-12-18", ["coke","nbaft","carcolor","reddwarf","fastfood","nfxfilm","bees"]),
 ("2026-12-19", ["ringfire","nike","ffchain","eplDraw","foodwater","grammy","piano"]),
 ("2026-12-20", ["snickers","monarchy","social","nflfav","snakes","icecream","bitcoin"]),
 ("2026-12-21", ["sp10","brain","winter","usparis","africa","youtube","gold18"]),
 ("2026-12-22", ["bigmac","iucn","carbrand","clothwear","passport","books","nflplay"]),
 ("2026-12-23", ["mobvideo","muscle","xmassong","nba3","spiva","usvehicle","redflag"]),
 ("2026-12-24", ["chips","moons","xmasmovie","imports","mammals","bigcat","monopoly"]),
 ("2026-12-25", ["xmastree","rem","richest","millionaire","trees","deadly","planeseats"]),
 ("2026-12-26", ["alphabet","nbahome","city","evstock","pets","console","wiki"]),
 ("2026-12-27", ["lettere","mcfranchise","fruit","incisors","starbucks","spotify","amazon3p"]),
 ("2026-12-28", ["facecards","coffee","park","eplplay","polyester","nfxseries","metals"]),
 ("2026-12-29", ["pawns","bats","nbatitles","eggshell","tesla","meat","dollar"]),
 ("2026-12-30", ["nbanever","blood","stadium","koala","darkenergy","weblang","spup"]),
]

bank = json.load(open("data/bank.json"))
qs = bank["questions"]
by_text = {q["text"].strip().lower(): q for q in qs}
next_id = max(q["id"] for q in qs) + 1
ids = {}
for day, keys in DAYS:
    for i, k in enumerate(keys):
        finale = i == 6
        if k in G:
            cat, text, ans, note, src, url = G[k]
            assert (i in (0, 1, 3, 4, 6)), (day, k)
            q = {"kind": "guess", "category": cat + (" · Finale" if finale else ""), "text": text, "answer": ans,
                 "note": note, "finale": finale, "source": src, "sourceUrl": url}
        else:
            cat, text, src, url, ranked, unl = T[k]
            assert i in (2, 5), (day, k)
            ta = [{"rank": r + 1, "texts": e.split("|")} for r, e in enumerate(ranked)]
            q = {"kind": "text", "category": cat, "text": text, "answer": None, "note": None, "finale": False,
                 "top1": ta[0]["texts"][0], "textAnswers": ta, "unlisted": unl, "source": src, "sourceUrl": url}
        ex = by_text.get(text.strip().lower())
        if ex:
            ids[k] = ex["id"]; continue
        q = {"id": next_id, **q}
        next_id += 1
        qs.append(q); by_text[text.strip().lower()] = q; ids[k] = q["id"]

json.dump(bank, open("data/bank.json", "w"), ensure_ascii=False, indent=1)
open("data/bank.json", "a").write("\n")

sched = json.load(open("data/schedule.json"))
have = {d["date"] for d in sched["days"]}
for day, keys in DAYS:
    if day not in have:
        sched["days"].append({"date": day, "ids": [ids[k] for k in keys]})
json.dump(sched, open("data/schedule.json", "w"), ensure_ascii=False, indent=1)
open("data/schedule.json", "a").write("\n")
print("bank:", len(qs), "next id:", next_id, "days:", len(sched["days"]))
