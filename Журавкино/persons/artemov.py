# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, different, mention, person

person("savva_feoktistovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m2/child", "savva_feoktistovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/44/member8", "savelij_feoktistovich"),
       mention("r1:Журавкино/?-?-?/1848/birth/m7/father", "savelij_feoktistovich_artemov"),
       mention("r1:Журавкино/12-1-1767/1850/household/50/member5", "savelij_feoktistovich"),
       mention("r1:Журавкино/57-1-431/1855/birth/f21/father", "savelij_feoktistovich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("emeljan_kondratevich_artemov",
       mention("r1:Журавкино/12-1-229/1795/household/22/member12", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/2/witness2", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m6/father", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/1/witness2", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m10/godfather", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m15/godfather", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f15/father", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-114/1824/death/f1/relative1", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-118/1826/death/m1/relative1", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f2/father", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-131/1829/death/f8/relative1", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/4/witness1", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m14/godfather", "emeljan_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/74/member2", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-1-404/1835/death/f15/relative1", "emeljan_kondratevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m3/father", "emeljan_kondratevich_artemov"),
       mention("r1:Журавкино/12-1-1767/1850/household/84/member1", "emeljan_kondratevich"))

person("ekaterina_evstafievna_artemova",
       mention("r1:Журавкино/12-1-1385/1834/household/74/member3", "ekaterina"),
       mention("r1:Журавкино/57-6-172/1837/birth/m3/mother", "ekaterina_evstafievna_artemova"),
       mention("r1:Журавкино/57-6-172/1837/marriage/7/witness4", "ekaterina_evstafievna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f11/godmother", "ekaterina_evstafievna"))

person("evdokija_mihajlovna_artemova",
       mention("r1:Журавкино/57-1-402/1831/birth/f6/child", "evdokija_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member7", "evdokija_mihajlovna"),
       mention("r1:Журавкино/?-?-?/1848/birth/m7/mother", "evdokija_mihajlovna_artemova"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member11", "evdokija_mihajlovna"))

# ai: Дочь Михаила Семёновича и жена Савелия двора 50 — две женщины: в сказке 1850 года обе, дочери 20 лет, и она ещё
# ai: в доме отца (двор 92), жене 26.
different(mention("r1:Журавкино/12-1-1767/1850/household/92/member11", "evdokija_mihajlovna"),
          mention("r1:Журавкино/12-1-1767/1850/household/50/member9", "evdokija_mihajlovna"))

person("anna_leontievna",
       mention("r1:Журавкино/57-6-172/1837/marriage/7/bride", "anna_leontievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m2/mother", "anna_leontievna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m11/mother", "anna_leontievna_artemova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m14/mother", "anna_leontievna"),
       mention("r1:Журавкино/12-1-1767/1850/household/50/member8", "anna_leontievna"))

person("stepan_feoktistovich",
       mention("r1:Журавкино/12-1-1385/1834/household/44/member7", "stepan_feoktistovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/7/groom", "stepan_feoktistovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m2/father", "stepan_feoktistovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m17/relative1", "stepan_feoktistovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m11/father", "stepan_feoktistovich_artemov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m14/father", "stepan_feoktistovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m12/relative1", "stepan_feoktistovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/50/member2", "stepan_feoktistovich"))
