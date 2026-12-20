\# Viikko 7: 7. Oma MCP-palvelin



Pyysin agenttia täydentämään puuttuvat työkalut ja se kirjoitti ne suoraan oikein. Dosctringit olivat varmasti parempia, kuin mitä olisin itse osannut ainakaan ensimmäisellä yrityksellä kirjoittaa ja ne sisälsivät esimerkkejä työkalujen käyttöön.



Muokkasin team\_players docstringiä niin, että se ei enää kuvannut työkalun oikeaa toimintaa. Agentti ei löytänyt tätä työkalua kysyessäni Anaheimin pelaajalistaa, vaan käytti Query-builder työkalua. Jos tätä työkalua ei olisi ollut saatavilla, luulen, että agentti olisi itse koostanut kysymäni tiedot haetusta datasta, joten uskon että olisin saanut tuloksen kuitenkin, joskin hitaammin ja vaikeasti.



MCP:itä käytettäessä agentin toiminta hämärtyy ehkä entisestään, sillä esimerkiksi sellaiset työkalut jotka antavat muokata data, voisi agentti muuttaa dataa haluamaansa muotoon ja esittää tätä käyttäjälle "totena". Mikään ei myöskään estä tarjoamasta käyttäjille MCP-palvelimia, joissa on jotain haitallisia ominaisuuksia ja palvelimet voivat mahdollistaa agentille pääsyn sellaisiin kriittisiin paikkoihin käyttäjän koneella, johon sillä ei normaalisti ole pääsyä. Olen käyttänyt useita MCP:itä clauden kanssa työssäni ja ne tarjoavat paljon hyötyjä eri ohjelmien käyttöön, mutta valtaosa erityisesti open-source ohjelmistoihin tehdyistä MCP:istä eivät ole ns. "virallisia" julkaisuja. Näen tässä isoja riskejä tulevaisuudessa varsinkin jos käyttäjällä ei ole käsitystä että mitä kaikkea MCP:t pystyvät tekemään (pahimmassa tapauksessa paljonkin haittaa) ja niitä ladataan epäluotettavista lähteistä. 

