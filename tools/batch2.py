import csv,json,shutil,os
G={10:"275020",9.5:"275021",9:"275022",8:"275024",7:"275026",5:"2750210",4:"2750212",2:"2750216"}
P="Pokémon TCG"
# key, cert, title, grader(PSA/BGS), grade, kind(P/Basketball/Baseball), year, language, price
D=[
("img011_0","158297863","2025 Topps Chrome Let's Go #LG-12 Dylan Harper PSA 10","PSA",10,"Basketball","2025","","3475.00"),
("img011_1","174040893","2025 Topps Cosmic Chrome Planetary Pursuit Earth #9 Dylan Harper PSA 10","PSA",10,"Basketball","2025","","2600.00"),
("img011_2","165521321","1998 Topps Roundball Royalty Refractor #R1 Michael Jordan PSA 7","PSA",7,"Basketball","1998","","2000.00"),
("img011_3","178232962","2021 Pokemon Japanese Stamp Box #227 Pikachu Full Art PSA 8","PSA",8,"P","2021","Japanese","1750.00"),
("img013_0","175777720","2003 Topps #221 LeBron James PSA 8","PSA",8,"Basketball","2003","","800.00"),
("img013_1","69393715","2008 Pokemon Japanese DP Cry from the Mysterious #442 Rayquaza Holo 1st Ed PSA 9","PSA",9,"P","2008","Japanese","300.00"),
("img013_2","175440945","1996 Bowman's Best Retro Refractor #TB13 Allen Iverson PSA 8","PSA",8,"Basketball","1996","","361.00"),
("img013_3","95815727","1994 Collector's Choice Gold Signature #390 Shaquille O'Neal PSA 9","PSA",9,"Basketball","1994","","108.00"),
("img015_0","0021849922","2004-05 SP Game Used Wood Impressions #MJ Michael Jordan Auto BGS 8 Auto 10","BGS",8,"Basketball","2004","","33500.00"),
("img015_1","0004045707","2005-06 SP Game Used Authentic Fabrics Auto #LJ LeBron James BGS 9.5 Auto 10","BGS",9.5,"Basketball","2005","","25000.00"),
("img015_2","63588543","2006 Finest Black Refractor #22 LeBron James PSA 9","PSA",9,"Basketball","2006","","3750.00"),
("img015_3","63018508","2005 Bowman Draft Picks & Prospects Chrome Xfractor #23 LeBron James PSA 9","PSA",9,"Basketball","2005","","4200.00"),
("img017_0","158897958","2006 All Pro Deal Playing Cards Kobe Bryant PSA 9","PSA",9,"Basketball","2006","","202.50"),
("img017_1","16867305","2003 Topps 1st Edition #225 Dwyane Wade PSA 10","PSA",10,"Basketball","2003","","2500.00"),
("img017_2","158907939","2006 Pokemon EX Holon Phantoms #58 Aron Reverse Holo PSA 7","PSA",7,"P","2006","English","71.00"),
("img017_3","158907862","2005 Pokemon EX Unseen Forces #62 Mareep Reverse Holo PSA 8","PSA",8,"P","2005","English","178.00"),
("img019_0","83088102","2023 Pokemon 151 Ultra Premium Collection #053 Mew ex PSA 10","PSA",10,"P","2023","English","577.86"),
("img019_1","59481213","1999 Pokemon Base Set #46 Charmander PSA 9","PSA",9,"P","1999","English","54.00"),
("img019_2","139530951","1999 Pokemon Base Set #6 Gyarados Holo PSA 2","PSA",2,"P","1999","English","39.99"),
("img019_3","158907932","2006 Pokemon EX Holon Phantoms #82 Surskit Reverse Holo PSA 8","PSA",8,"P","2006","English","43.00"),
("img021_0","175777708","2026 Bowman Crystallized Gold Refractor #BWC-18 Roman Anthony PSA 10","PSA",10,"Baseball","2026","","3500.00"),
("img021_1","175777731","2015 Pokemon Japanese M Rayquaza EX Battle Deck #006 M Rayquaza EX PSA 9","PSA",9,"P","2015","Japanese","94.55"),
("img021_2","175777733","2025 Bowman Chrome Prospects Auto Purple Refractor Rainiel Rodriguez PSA 10","PSA",10,"Baseball","2025","","801.00"),
("img021_3","175777707","2026 Bowman Crystallized #BWC-18 Roman Anthony PSA 10","PSA",10,"Baseball","2026","","850.00"),
("img023_0","159758792","2001 Pokemon Neo Discovery #12 Tyranitar Holo PSA 4","PSA",4,"P","2001","English","52.00"),
("img023_1","167496421","1999 Pokemon Japanese CD Promo #150 Mewtwo Glossy PSA 5","PSA",5,"P","1999","Japanese","82.00"),
("img023_2","124373565","2016 Pokemon XY Black Star Promo #XY121 Charizard EX Full Art PSA 5","PSA",5,"P","2016","English","129.00"),
("img023_3","105792592","2005 Pokemon Japanese PokePark Grand Opening Promo #46 PokePark's Whismur PSA 8","PSA",8,"P","2005","Japanese","112.00"),
("img025_0","155270128","1994 Emotion N-Tense #7 Shaquille O'Neal PSA 8","PSA",8,"Basketball","1994","","224.00"),
("img025_1","157266247","1997 Ultra Star Power Plus #17 Hakeem Olajuwon PSA 8","PSA",8,"Basketball","1997","","114.00"),
("img025_2","177886692","1994 Flair Hot Gloves #1 Barry Bonds PSA 9","PSA",9,"Baseball","1994","","201.50"),
("img025_3","176495857","1999 Upper Deck Black Diamond Jordan Diamond Gallery #DG9 Michael Jordan PSA 9","PSA",9,"Basketball","1999","","328.00"),
("img027_0","163773280","2005 Pokemon EX Delta Species #41 Dragonair Reverse Holo PSA 8","PSA",8,"P","2005","English","227.00"),
("img027_1","135967958","1997 Pokemon Japanese Rocket #149 Dark Dragonite Holo PSA 9","PSA",9,"P","1997","Japanese","310.00"),
("img027_2","164520113","2015 Pokemon Japanese XY Promo Battle Festa #176 Mewtwo PSA 10","PSA",10,"P","2015","Japanese","244.39"),
("img027_3","163453287","2002 Pokemon Expedition #39 Charizard PSA 7","PSA",7,"P","2002","English","288.00"),
("img029_0","167000014","2008 Pokemon Legends Awakened #140 Azelf LV.X Holo PSA 8","PSA",8,"P","2008","English","320.00"),
("img029_1","179523953","2003 Pokemon Aquapolis #H30 Victreebel Holo PSA 8","PSA",8,"P","2003","English","255.00"),
("img029_2","159843394","1999 Pokemon Base Set #2 Blastoise Holo PSA 8","PSA",8,"P","1999","English","384.50"),
("img029_3","80400983","1997 Pokemon Japanese Jungle #143 Snorlax Holo PSA 9","PSA",9,"P","1997","Japanese","249.50"),
]
bad=[d[2] for d in D if len(d[2])>80]; assert not bad,bad
B='https://raw.githubusercontent.com/22scards/ebay-card-photos/main/cards/'
os.makedirs('/home/claude/ebay-card-photos/cards',exist_ok=True)
for d in D:
  k=d[0];back=f"img{int(k[3:6])+1:03d}{k[6:]}"
  shutil.copy(f'b2/{k}.jpg',f'/home/claude/ebay-card-photos/cards/{d[1]}_front.jpg')
  shutil.copy(f'b2/{back}.jpg',f'/home/claude/ebay-card-photos/cards/{d[1]}_back.jpg')
tail=["FixedPrice","GTC"]
end=["1","Netcong, nj","07834","0","3","lbs","CDP Default Fulfillment Policy (Calculated)","Returns","Payment"]
def desc(t,c,gr): return f"{t} - {'PSA' if gr=='PSA' else 'Beckett'} certified, cert #{c}. Photos show the actual card in its holder. Buy with Confidence"
A="*Action(SiteID=US|Country=US|Currency=USD|Version=1193|CC=UTF-8)"
HP=[A,"CustomLabel","*Category","*Title","*ConditionID","CD:Professional Grader - (ID: 27501)","CD:Grade - (ID: 27502)","CDA:Certification Number - (ID: 27503)","*C:Game","C:Card Name","C:Year Manufactured","C:Set","C:Card Number","C:Finish","C:Language","PicURL","*Description","*Format","*Duration","*StartPrice","*Quantity","*Location","PostalCode","WeightMajor","WeightMinor","WeightUnit","ShippingProfileName","ReturnProfileName","PaymentProfileName"]
HS=[A,"CustomLabel","*Category","*Title","*ConditionID","CD:Professional Grader - (ID: 27501)","CD:Grade - (ID: 27502)","CDA:Certification Number - (ID: 27503)","*C:Sport","C:Player/Athlete","C:Year Manufactured","C:Set","C:Card Number","C:Parallel/Variety","PicURL","*Description","*Format","*Duration","*StartPrice","*Quantity","*Location","PostalCode","WeightMajor","WeightMinor","WeightUnit","ShippingProfileName","ReturnProfileName","PaymentProfileName"]
pk,sp=[HP],[HS]
for k,c,t,gr,g,kind,y,lang,p in D:
  pic=f"{B}{c}_front.jpg|{B}{c}_back.jpg";gcode=G[g];grc="275010" if gr=="PSA" else "275013"
  if kind=="P": pk.append(["Add",c,"183454",t,"2750",grc,gcode,c,P,"",y,"","","",lang,pic,desc(t,c,gr)]+tail+[p]+end)
  else: sp.append(["Add",c,"261328",t,"2750",grc,gcode,c,kind,"",y,"","","",pic,desc(t,c,gr)]+tail+[p]+end)
for name,rows in (('pokemon',pk),('sports',sp)):
  with open(f'/home/claude/ebay-card-photos/uploads/ebay-upload-{name}-batch2.csv','w',newline='',encoding='utf-8') as f:
    csv.writer(f,quoting=csv.QUOTE_ALL,lineterminator='\r\n').writerows(rows)
  print(name,len(rows)-1)
