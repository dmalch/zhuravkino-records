# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ilarion_platonovich",
       mention("r1:Журавкино/12-1-1385/1834/household/55/member7", "ilarion_platonovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/2/groom", "ilarion_platonovich_oskin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f10/father", "ilarion_platonovich"),
       mention("r1:Журавкино/57-1-423/1849/birth/f31/father", "ilarion_platonovich_oskin"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member4", "ilarion_platonovich"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m17/father", "ilarion_platonovich_fokin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f8/father", "ilarion_platonovich"),
       mention("r1:Журавкино/57-1-434/1859/birth/m13/father", "ilarion_platonovich"),
       name=Name(surname="Оскин", aliases=["Фокин", "Оськин"]))

person("tatjana_ionovna_oskina",
       mention("r1:Журавкино/57-1-405/1839/birth/f4/godmother", "tatjana_ionovna_oskina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m20/godmother", "tatjana_ionovna_oskina"))

person("irina_vasilevna_oskina",
       mention("r1:Журавкино/57-1-423/1849/birth/f31/mother", "irina_vasilevna_oskina"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member8", "irina_vasilevna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m17/mother", "irina_vasilevna_fokina"),
       mention("r1:Журавкино/57-1-431/1855/birth/f8/mother", "irina_vasilevna"),
       mention("r1:Журавкино/57-1-434/1859/birth/m13/mother", "irina_vasilevna"),
       name=Name(aliases=["Фокина"]))

person("mavra_platonovna_oskina",
       mention("r1:Журавкино/57-6-225/1841/birth/f10/godmother", "mavra_platonovna_oskina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f14/godmother", "mavra_platonovna_oskina"),
       name=Name(aliases=["Оськина"]))

# ai: Родилась 3.09.1849; в ревизии 1850 года (двор 63) ей год.
person("feodora_ilarionovna_oskina",
       mention("r1:Журавкино/57-1-423/1849/birth/f31/child", "feodora_ilarionovna_oskina"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member9", "feodora_ilarionovna"))
