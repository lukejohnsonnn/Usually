# Appends Hive Hunt lists for Dec 18-30, 2026 to data/hunts.json, in rotation order.
# Appending keeps every earlier day on the list it already had (the rotation index
# for those days doesn't change). Run once; it refuses to add a prompt twice.
import json, pathlib

P = pathlib.Path(__file__).resolve().parents[2] / "data" / "hunts.json"

NEW = [  # (prompt, [[label, alias, ...], ...], [unlisted], source)
 ("Name the five Great Lakes.",
  [["Superior","Lake Superior"],["Michigan","Lake Michigan"],["Huron","Lake Huron"],["Erie","Lake Erie"],["Ontario","Lake Ontario"]],
  ["Champlain","Lake Champlain","Tahoe","Great Salt Lake"], "US EPA: the five Great Lakes."),
 ("Name the four Teenage Mutant Ninja Turtles.",
  [["Leonardo","Leo"],["Michelangelo","Mikey","Michaelangelo"],["Donatello","Donnie","Don"],["Raphael","Raph"]],
  ["Splinter","Shredder","April"], "Teenage Mutant Ninja Turtles (Eastman and Laird, 1984)."),
 ("Name the six Infinity Stones from the Marvel movies.",
  [["Space","Space Stone","Tesseract"],["Mind","Mind Stone"],["Reality","Reality Stone","Aether"],["Power","Power Stone"],["Time","Time Stone"],["Soul","Soul Stone"]],
  ["Ego","Love"], "Marvel Cinematic Universe, Avengers: Infinity War (2018)."),
 ("Name the five members of the Scooby-Doo gang (Scooby included).",
  [["Scooby-Doo","Scooby","Scooby Doo"],["Shaggy","Shaggy Rogers","Norville"],["Fred","Fred Jones","Freddie"],["Daphne","Daphne Blake"],["Velma","Velma Dinkley"]],
  ["Scrappy","Scrappy-Doo"], "Scooby-Doo, Where Are You! (Hanna-Barbera, 1969)."),
 ("Name the four countries of the United Kingdom.",
  [["England"],["Scotland"],["Wales"],["Northern Ireland"]],
  ["Ireland","Great Britain","Britain","Isle of Man"], "UK Government: the UK is made up of England, Scotland, Wales and Northern Ireland."),
 ("Name the gifts in \"The Twelve Days of Christmas\".",
  [["A partridge in a pear tree","Partridge","Partridge in a pear tree","Pear tree"],["Turtle doves","Two turtle doves","Doves","Turtle dove"],["French hens","Three French hens","Hens"],
   ["Calling birds","Four calling birds","Colly birds","Collie birds"],["Golden rings","Five golden rings","Gold rings","Rings"],["Geese a-laying","Six geese a-laying","Geese","Geese a laying"],
   ["Swans a-swimming","Seven swans a-swimming","Swans","Swans a swimming"],["Maids a-milking","Eight maids a-milking","Maids","Maids a milking"],["Ladies dancing","Nine ladies dancing","Ladies"],
   ["Lords a-leaping","Ten lords a-leaping","Lords","Lords a leaping"],["Pipers piping","Eleven pipers piping","Pipers"],["Drummers drumming","Twelve drummers drumming","Drummers"]],
  ["Reindeer","Snowman","Candy canes"], "The Twelve Days of Christmas (traditional English carol, modern lyrics)."),
 ("Name Santa's nine reindeer.",
  [["Dasher"],["Dancer"],["Prancer"],["Vixen"],["Comet"],["Cupid"],["Donner","Donder","Dunder"],["Blitzen","Blixem","Blixen"],["Rudolph","Rudolf"]],
  ["Olive","Sven"], "A Visit from St. Nicholas (1823) names eight; Rudolph joined in 1939."),
 ("Name the four Beatles.",
  [["John Lennon","John","Lennon"],["Paul McCartney","Paul","McCartney"],["George Harrison","George","Harrison"],["Ringo Starr","Ringo","Starr","Richard Starkey"]],
  ["Pete Best","Stuart Sutcliffe","Yoko Ono"], "The Beatles' classic line-up, 1962-1970."),
 ("Name the four Hogwarts houses.",
  [["Gryffindor"],["Slytherin"],["Hufflepuff"],["Ravenclaw"]],
  ["Durmstrang","Beauxbatons"], "J.K. Rowling, Harry Potter and the Philosopher's Stone (1997)."),
 ("Name the four presidents carved on Mount Rushmore.",
  [["George Washington","Washington"],["Thomas Jefferson","Jefferson"],["Theodore Roosevelt","Teddy Roosevelt","Roosevelt","Teddy"],["Abraham Lincoln","Lincoln","Abe Lincoln"]],
  ["Franklin Roosevelt","FDR","John F. Kennedy","JFK"], "National Park Service: Mount Rushmore National Memorial."),
 ("Name the five colours of the Olympic rings.",
  [["Blue"],["Yellow"],["Black"],["Green"],["Red"]],
  ["White","Orange","Purple"], "International Olympic Committee: the Olympic rings."),
 ("Name the seven countries of the G7.",
  [["United States","USA","US","America","United States of America"],["United Kingdom","UK","Britain","Great Britain"],["France"],["Germany"],["Italy"],["Japan"],["Canada"]],
  ["Russia","China","India","European Union","EU"], "G7: Canada, France, Germany, Italy, Japan, the UK and the US (the EU also attends)."),
 ("Name the eight Ivy League universities.",
  [["Harvard"],["Yale"],["Princeton"],["Columbia"],["Brown"],["Dartmouth"],["Cornell"],["Penn","University of Pennsylvania","UPenn"]],
  ["Stanford","MIT","Duke","Penn State","Georgetown"], "The Ivy League: the eight member universities."),
]

data = json.loads(P.read_text())
have = {l["prompt"] for l in data["lists"]}
next_id = max(l["id"] for l in data["lists"]) + 1
added = 0
for prompt, entries, unlisted, source in NEW:
    if prompt in have:
        continue
    data["lists"].append({"id": next_id, "prompt": prompt, "entries": entries, "unlisted": unlisted, "source": source})
    next_id += 1; added += 1
P.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
print("added", added, "lists; last id", next_id - 1)
