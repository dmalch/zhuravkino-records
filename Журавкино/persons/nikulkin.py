# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("karp_petrovich_nikulkin",
       mention("r1:Журавкино/57-6-79а/1812/birth/m12/child", "karp_petrovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/5/groom", "karp_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f22/father", "fedor_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member16", "karp_petrovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m23/father", "karp_petrovich_mikulkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/m15/godfather", "karp_petrovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m16/godfather", "karp_petrovich_nikulkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f25/father", "karp_petrovich_nikulkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/1/witness4", "karp_petrovich_mikulkin"),
       mention("r1:Журавкино/57-1-425а/1850/birth/m2/father", "karp_petrovich_nikulkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member4", "karp_petrovich"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/relative2", "karp_petrovich_nikulkin"),
       name=Name(surname="Никулкин", aliases=["Микулкин"]),
       reject=[Reject(Name(given="Федор"))])

# ai: Фамилию пишут «Никулкина» и «Микулкина».
person("evdokija_savelievna_nikulkina",
       mention("r1:Журавкино/57-6-148/1832/marriage/5/bride", "evdokija_savelevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f22/mother", "evdokija_savelevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member17", "evdokija"),
       mention("r1:Журавкино/57-6-172/1837/birth/m23/mother", "evdokija_savelevna_mikulkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f25/mother", "evdokija_savelevna_nikulkina"),
       mention("r1:Журавкино/57-1-425а/1850/birth/m2/mother", "evdokija_savelevna_nikulkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member9", "evdokija_savelevna"),
       name=Name(surname="Никулкина", aliases=["Микулкина"]))

person("gavriil_jakovlevich_nikulkin",
       mention("r1:Журавкино/57-7-81/1904/birth/f38/father", "gavriil_jakovlevich_nikulkin"),
       mention("r1:Журавкино/57-7-81/1904/birth/m39/father", "gavriil_jakovlevich_nikulkin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m90/father", "gavriil_jakovlevich_nikulkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/507/person", "gavriil_jakovlevich_nikulkin"))

person("praskovja_egorovna_nikulkina",
       mention("r1:Журавкино/57-7-81/1904/birth/f38/mother", "praskovja_egorovna_nikulkina"),
       mention("r1:Журавкино/57-7-81/1904/birth/m39/mother", "praskovja_egorovna_nikulkina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m90/mother", "praskovja_egorovna_nikulkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/508/person", "praskovja_egorovna_nikulkina"))

person("fedor_aggeevich_nikulkin",
       mention("r1:Журавкино/57-7-81/1907/birth/f82/father", "fedor_aggeevich_nikulkin"),
       mention("r1:Журавкино/57-8-87/1911/birth/m69/godfather", "fedor_aggeevich_nikulkin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m122/godfather", "fedor_aggeevich_nikulkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/509/person", "fedor_aggeevich_nikulkin"))

# ai: Дочь Карпа Петровича, родилась 10.11.1840. В ревизии 1850 года (двор 102) ей «8 лет», почти на
# ai: два года меньше; другой Степаниды у Карпа нет.
person("stepanida_karpovna_nikulkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f25/child", "stepanida_karpovna_nikulkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member11", "stepanida_karpovna"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m4/godmother", "stepanida_karpovna_nikulkina"),
       mention("r1:Журавкино/57-6-407/1857/birth/f3/godmother2", "stepanida_karpovna_nikulkina"))

person("tatjana_dmitrievna_nikulkina",
       mention("r1:Журавкино/57-7-81/1907/birth/f82/mother", "tatjana_dmitrievna_nikulkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/510/person", "tatjana_dmitrievna_nikulkina"))
