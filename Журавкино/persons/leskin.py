# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("domna_konstantinovna",
       mention("r1:Журавкино/57-6-36/1801/birth/f1/child", "domnika_konstantinovna"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/2/member6", "domna_konstantinovna"),
       mention("r1:Журавкино/57-1-396/1819/marriage/1/bride", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f1/godmother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f39/godmother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m16/godmother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m9/mother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f9/godmother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f16/godmother", "domna_konstantinovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member9", "domna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f7/godmother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-1-404/1835/marriage/9/witness4", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f4/mother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m12/godmother", "domna_konstantinovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f18/mother", "domna_konstantinovna_leskina"),
       name=Name(given="Домна", aliases=["Домника"]))

person("grigorij_antonovich",
       mention("r1:Журавкино/57-6-40а/1801/birth/m2/child", "grigorij_antonovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member13", "grigorij_antonovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member6", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m29/godfather", "grigorij_antonovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/1/groom", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f1/father", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m3/godfather", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f23/father", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-118/1826/death/f12/relative1", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m36/father", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m9/relative1", "grigorij_antonovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f40/father", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-131/1829/death/f4/relative1", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f23/father", "grigorij_antonovich"),
       mention("r1:Журавкино/57-1-402/1831/death/f13/relative1", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/7/witness2", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f6/godfather", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m9/father", "grigorij_antonovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member8", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f4/father", "grigorij_antonovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f3/godfather", "grigorij_antonovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f1/godfather", "grigorij_antonovich_leskin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f18/father", "grigorij_antonovich_leskin"),
       mention("r1:Журавкино/57-1-405/1839/death/f14/relative1", "grigorij_antonovich_leskin"),
       mention("r1:Журавкино/57-1-405/1839/death/m16/deceased", "grigorij_antonovich_leskin"))

person("trifon_antonovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m5/child", "trifon_antonovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member9", "trofim_antonovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member12", "trifon_antonovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/3/groom", "trifon_antonovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m22/father", "trifon_antonovich_leskin"),
       mention("r1:Журавкино/57-1-405/1839/death/m1/relative1", "trifon_antonovich_leskin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m30/father", "trifon_antonovich_leskin"),
       name=Name(aliases=["Трофим"]))

person("terentij_fedorovich",
       mention("r1:Журавкино/57-1-395/1817/birth/m12/child", "terentij_fedorovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/2/member5", "terentij_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m22/godfather", "terentij_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m25/godfather", "terentij_fedorovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m1/godfather", "terentij_fedorovich_leskin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f6/godfather", "terentij_fedorovich_leskin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f1/father", "terentij_fedorovich_leskin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f22/godfather", "terentij_fedorovich_leskin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/2/witness1", "terentij_fedorovich_leskin"))

person("anna_daniilovna_leskina",
       mention("r1:Журавкино/57-1-404/1835/marriage/3/bride", "anna_daniilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m22/mother", "anna_daniilovna_leskina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m30/mother", "anna_daniilovna_leskina"))

person("lavrentij_trifonovich_leskin",
       mention("r1:Журавкино/57-6-181/1838/birth/m22/child", "lavrentij_trifonovich_leskin"),
       mention("r1:Журавкино/57-1-405/1839/death/m1/deceased", "lavrentij_trifonovich_leskin"))

person("glikerija_grigorevna",
       mention("r1:Журавкино/57-1-405/1839/birth/f18/child", "glikerija_grigorevna_leskina"),
       mention("r1:Журавкино/57-1-405/1839/death/f14/deceased", "glikerija_grigorevna"))

# ai: Из Авдалова, дочь Фёдора Александровича Лескина, умершего в 1840 году. Дважды крестила у Власа
# ai: Митрофановича Ярмошкина: Евдокию (1840, женская № 14) и Феоктиста (1842, мужская № 1).
person("ekaterina_fedorovna_leskina",
       mention("r1:Журавкино/57-1-406/1840/birth/f14/godmother", "ekaterina_fedorovna_leskina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m1/godmother", "ekaterina_fedorovna_leskina"))

person("matrona_evdokimovna_leskina",
       mention("r1:Журавкино/57-1-405/1839/birth/m7/godmother", "matrona_evdokimovna_leskina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f1/mother", "matrona_evdokimovna_leskina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m19/godmother", "matrona_evdokimovna_leskina"))
