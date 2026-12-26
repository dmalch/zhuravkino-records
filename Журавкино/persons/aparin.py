# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: В 1842 году (женская № 34) фамилия написана «Апаренова».
person("elena_andreevna_aparina",
       mention("r1:Журавкино/57-1-400/1828/marriage/9/bride", "elena_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member8", "elena"),
       mention("r1:Журавкино/57-6-168/1836/birth/m17/mother", "elena_andreevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f21/mother", "elena_andreevna_aparina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f12/mother", "elena_andreevna_aparina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f34/mother", "elena_andreevna_aparenova"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member8", "elena_andreevna"),
       name=Name(surname="Апарина", aliases=["Ивановна", "Апаренова"]))

person("nikon_andreevich_aparin",
       mention("r1:Журавкино/57-1-391/1810/birth/m5/child", "nikon_andreevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/9/groom", "nikon_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member7", "nikon_andreevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m17/father", "nikon_andreevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f14/godfather", "nikon_andreevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f21/father", "nikon_andreevich_aparin"),
       mention("r1:Журавкино/57-1-405/1839/death/f9/relative1", "nikon_andreevich_aparin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f12/father", "nikon_andreevich_aparin"),
       mention("r1:Журавкино/57-6-225/1841/death/f21/relative1", "nikon_andreevich_aparin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f34/father", "nikon_andreevich_aparenov"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member5", "nikon_andreevich"),
       name=Name(surname="Апарин", aliases=["Апаренов"]))

# ai: Родилась 10.07.1838 (женская № 21), умерла 11.08.1839 (женская № 9), «1 год». Имена двух
# ai: сестёр, Марины и Марии, писец в записях о смерти перепутал: по возрасту первой умерла Марина,
# ai: а Мария, родившаяся в 1840 году, умерла 29.09.1841.
person("marina_nikonovna_aparina",
       mention("r1:Журавкино/57-6-181/1838/birth/f21/child", "marina_nikonovna_aparina"),
       mention("r1:Журавкино/57-1-405/1839/death/f9/deceased", "marija_nikonovna"),
       name=Name(aliases=["Марья"]))

person("marija_nikonovna_aparina",
       mention("r1:Журавкино/57-1-406/1840/birth/f12/child", "marija_nikonovna_aparina"),
       mention("r1:Журавкино/57-6-225/1841/death/f21/deceased", "marina_nikonovna"),
       name=Name(aliases=["Марина"]))

person("agafon_andreevich_aparin",
       mention("r1:Журавкино/57-6-100/1820/marriage/11/groom", "agafon_andreevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f7/father", "agafon_andreevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m5/father", "agafon_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member3", "agafon_andreevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f10/father", "agafon_andreevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m6/father", "agafon_andreevich_aparin"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member2", "agafon_andreevich"))

person("praskovja_ivanovna_aparina",
       mention("r1:Журавкино/57-6-100/1820/marriage/11/bride", "praskovja_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member4", "praskovja"),
       mention("r1:Журавкино/57-1-404/1835/birth/f10/mother", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m6/mother", "praskovja_ivanovna_aparina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f5/godmother", "praskovja_ivanovna_aparina"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member3", "praskovja_gavriilovna"),
       name=Name(aliases=["Гаврииловна"]))
