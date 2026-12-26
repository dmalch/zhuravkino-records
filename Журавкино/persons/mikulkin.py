# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, Residence, mention, person

person("fedor_petrovich",
       mention("r1:Журавкино/57-6-131/1829/marriage/6/groom", "fedor_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m35/father", "fedor_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member13", "fedor_petrovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f7/father", "fedor_petrovich_mikulkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m36/father", "fedor_petrovich_mikulkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member1", "fedor_petrovich"))

person("anna_gordeevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f41/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-131/1829/marriage/6/bride", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-134/1830/marriage/2/witness4", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f38/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m39/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m35/mother", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m7/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m12/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m4/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member14", "anna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m2/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f19/godmother", "anna_gordeevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f7/mother", "anna_gordeevna_mikulkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m36/mother", "anna_gordeevna_mikulkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m7/godmother", "anna_gordeevna_mikulkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member6", "anna_gavriilovna"),
       name=Name(surname="Микулкина", aliases=["Микулькина"]),
       reject=[Reject(Name(patronymic="Гаврииловна"))])

# ai: Отец Петра, жениха 1842 года (№ 1): в этой записи отец «Микулкин», а сын «Митков». В ревизиях
# ai: он «Лаврентий Петрович»: жена Мелания Федотовна и дети те же.
person("illarion_petrovich",
       mention("r1:Журавкино/57-1-396/1819/birth/m6~сент/father", "ilarion_petrovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m13/father", "ilarion_petrovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m5/relative1", "ilarion_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m26/father", "ilarion_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member3", "lavrentij_petrovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m23/father", "ilarion_petrovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/1/relative1", "ilarion_petrovich_mikulkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/101/member1", "lavrentij_petrovich"))

# ai: Фамилию пишут то «Микулкин», то «Шумарин»: «Шумарин» он, например, в 1840 году (женская № 25),
# ai: когда крестил у брата Карпа, и в 1847-м, когда был свидетелем на венчании (№ 16). Первая жена
# ai: Агриппина Григорьевна, вторая Феодосия Фокична.
person("spiridon_petrovich_nikulkin",
       mention("r1:Журавкино/1049-10-90/1799/birth/m1/child", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/1/groom", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f16/father", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f13/relative1", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f22/godfather", "spiridon_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member10", "spiridon_petrovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f7/relative1", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m28/father", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m23/godfather", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m32/relative1", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/4/witness2", "spiridon_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f23/father", "spiridon_petrovich_mikulkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f25/godfather", "spiridon_petrovich_shumarin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/witness2", "spiridon_petrovich_mikulkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/4/witness3", "spiridon_petrovich_mikulkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f9/godfather", "spiridon_petrovich_mikulkin"),
       mention("r1:Журавкино/57-6-304/1847/marriage/16/witness4", "spiridon_petrovich_shumarin"),
       mention("r1:Журавкино/12-1-1767/1850/household/103/member2", "spiridon_petrovich"),
       name=Name(surname="Микулкин", aliases=["Шумарин"]))

person("jakov_karpovich_nikulkin",
       mention("r1:Журавкино/57-6-172/1837/birth/m23/child", "jakov_karpovich_mikulkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member5", "jakov_karpovich"))

person("feodosija_fokichna_nikulkina",
       mention("r1:Журавкино/57-6-79а/1812/birth/f5/child", "feodosija_fokichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member11", "feodosija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m28/mother", "feodosija_fokichna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f23/mother", "feodosija_fokichna_mikulkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/103/member5", "feodosija_fokichna"))

person("anna_spiridonovna_nikulkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f23/child", "anna_spiridonovna_mikulkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/103/member6", "anna_spiridonovna"))

person("tatjana_karpovna",
       mention("r1:Журавкино/57-6-118/1826/marriage/6/bride", "tatjana_karpovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m35/godmother", "tatjana_karpovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m23/godmother", "tatjana_karpovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f7/godmother", "tatjana_karpovna_mikulkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f25/godmother", "tatjana_karpovna_nikulkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m36/godmother", "tatjana_karpovna_mikulkina"),
       name=Name(surname="Микулкина", aliases=["Никулкина"]),
       fixed=[Residence("Журавкино")])

# ai: Родилась 24.01.1839; в ревизии 1850 года (двор 102) «Аксинья», 10 лет.
person("ksenija_fedorovna_mikulkina",
       mention("r1:Журавкино/57-1-405/1839/birth/f7/child", "ksenija_fedorovna_mikulkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member7", "ksenija_fedorovna"))
