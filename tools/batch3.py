import json,shutil
G={10:"275020",9.5:"275021",9:"275022",8.5:"275023",8:"275024",7:"275026",6:"275028"}
D=[
("img031_0","96421052","1997 Stadium Club One of a Kind #146 Kobe Bryant PSA 6","PSA",6,"Basketball","1997","","6311.00"),
("img031_1","56109025","2009 Pokemon Platinum #SH6 Vulpix Reverse Holo PSA 8","PSA",8,"P","2009","English","650.00"),
("img031_2","47721442","1998 Topps Gold Label Red Label #GL3 Kobe Bryant PSA 6","PSA",6,"Basketball","1998","","4500.00"),
("img031_3","175777716","1998 Flair Showcase Takeit2.net #1 Scottie Pippen PSA 8","PSA",8,"Basketball","1998","","400.00"),
("img033_0","175777710","1999 SkyBox Premium More Good Stuff #5 Tim Duncan PSA 7","PSA",7,"Basketball","1999","","5500.00"),
("img033_1","175777711","1999 SkyBox Premium Club Vertical #2 Tim Duncan PSA 6","PSA",6,"Basketball","1999","","1200.00"),
("img033_2","65816449","1997 Topps O-Pee-Chee #123 Michael Jordan PSA 9","PSA",9,"Basketball","1997","","4750.00"),
("img033_3","175777712","1999 Ultra Millennium Men #10 Tim Duncan PSA 8","PSA",8,"Basketball","1999","","1800.00"),
("img035_0","0017924002","2015-16 Select Prizms Tie Dye #292 Kobe Bryant BGS 9.5","BGS",9.5,"Basketball","2015","","6500.00"),
("img035_1","0020220773","2014-15 National Treasures Clutch Factor Jersey Auto Prime Durant /10 BGS 8.5","BGS",8.5,"Basketball","2014","","2950.00"),
("img035_2","179533833","1998 SkyBox Premium Slam Funk #4 Shaquille O'Neal PSA 8","PSA",8,"Basketball","1998","","2000.00"),
("img035_3","176552868","1995 Ultra Scoring Kings #4 Michael Jordan PSA 8","PSA",8,"Basketball","1995","","925.00"),
("img037_0","46269597","2002 Topps Chrome Coast to Coast Refractor #CC7 Kobe Bryant PSA 8","PSA",8,"Basketball","2002","","915.00"),
("img037_1","51065469","1998 Topps East-West Refractor #EW9 Allen Iverson Gary Payton PSA 9","PSA",9,"Basketball","1998","","1194.36"),
("img037_2","175777723","1996 Topps Season's Best #1 Michael Jordan PSA 7","PSA",7,"Basketball","1996","","670.00"),
("img037_3","0006650479","1993-94 Fleer Living Legends #4 Michael Jordan BGS 9.5","BGS",9.5,"Basketball","1993","","3750.00"),
("img039_0","175777718","1999 Upper Deck Star Surge #S1 Michael Jordan PSA 9","PSA",9,"Basketball","1999","","725.00"),
("img039_1","175777722","1997 Fleer Total O #5 Michael Jordan PSA 6","PSA",6,"Basketball","1997","","174.00"),
("img039_2","148033828","1999 Topps Pokemon Movie Edition #E6 Charizard PSA 8","PSA",8,"P","1999","English","40.00"),
("img039_3","148033846","1999 Topps Pokemon Movie Edition #50 The Tail End of the Race PSA 9","PSA",9,"P","1999","English","62.40"),
]
for d in D: assert len(d[2])<=80,(len(d[2]),d[2])
for d in D:
  k=d[0];back=f"img{int(k[3:6])+1:03d}{k[6:]}"
  shutil.copy(f'b3/{k}.jpg',f'/home/claude/ebay-card-photos/cards/{d[1]}_front.jpg')
  shutil.copy(f'b3/{back}.jpg',f'/home/claude/ebay-card-photos/cards/{d[1]}_back.jpg')
PK=[[c,t,"275010" if gr=="PSA" else "275013",G[g],y,l,p] for k,c,t,gr,g,kind,y,l,p in D if kind=="P"]
SP=[[c,t,"275010" if gr=="PSA" else "275013",G[g],kind,y,p] for k,c,t,gr,g,kind,y,l,p in D if kind!="P"]
open('b3_data.js','w').write("const PK="+json.dumps(PK,ensure_ascii=False)+";\nconst SP="+json.dumps(SP,ensure_ascii=False)+";")
print(len(PK),len(SP))
