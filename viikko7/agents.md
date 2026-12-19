\# Viikko 7: 5. Web-käyttöliittymä agentin avulla



Agentti ei aluksi päätynyt oikeaan ratkaisuun, vai käytännössä kirjoitti pelilogiikan uudelleen web-käyttöliittymämoduuliin. Jouduin kaksi kertaa ohjeistamaan sitä käyttämään olemassaolevaa koodia ja tekemään siihen pieniä muutoksia, jotta se sopi web-käyttöliittymälogiikkaan. Tämä tuli melko helposti ilmi katsoessani copilot ehdottamia muutoksia ja mietin, että miten paljon samoja importteja "pelkkä" graafinen käyttöliittymä joutuu tekemään. Tämä oli ainoa kerta kun jouduin puuttumaan agentin tekemisiin.



Agentin toteuttamat testit vaikuttivat ihan hyviltä ja ne jopa rikkoutuivat uuden ominaisuuden kanssa, kuten kuuluikin. 



Agentin koodi ei ole luettavuudeltaan ihan priimaluokkaa, erityisesti web-käyttöliittymän osalta. Luettavuutta olisi voinut ehkä helpottaa, että käyttöliittymän ulkoasu olisi ollut html -tiedostossa eikä vain yhdessä python moduulissa pötkönä. Itse tekemäni muutos sovelluksen voittologiikkaan oli helppo tehdä varsinkin kun ohjelma oli jo melko tuttu edellisesti refaktorointitehtävästä.



Nähdäkseni agentti noudatti prompt-tiedoston ohjeita: Ainakin se teki löydöksiä pyytämistäni asioista, sekä teki asiat oikeassa järjestyksessä. Kysyin myös agentilta että toimiko se promptin mukaan ja väitti toimineensa. 



Katselmointi löysi pari mainintaa parannetun tekoälyn yleisimmän siirron valinnasta sekä uuteen pelaajien nimeämiseen liittyvään toiminnallisuuteen liittyviä Bugeja, kuten vanhentuneita tekstejä sekä kohdan, jossa pelaajanimet jätetään käyttämättä. Tietoturvasta katselmointi huomautti, että käyttäjäsessioiden lukumäärälle ei ole mitään rajoja, joten sellaiset kannattaisi lisätä + vanhentumissäännöt. 



Lähinnä tässä ehkä opin, että copilotin ulosanti ja suorituskyky ei tunnu vastaavan Claude Codea, ainakaan standarditasolla. Kun muutin voittologiikkaa ja mainitsin tästä agentille pyytäen tekemään testit, se teki "vain" testit eikä mitään muuta: Olen varma että Claude olisi ainakin huomauttanut että sovelluksessa on useita kovakoodattuja tekstejä, jotka sisältävät tietoa vanhasta voittologiikasta".

