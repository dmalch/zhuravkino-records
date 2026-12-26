# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ilja_efimovich_chirkov",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/3/member4", "ilja_efimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member3", "ilja_efimovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/9/groom", "ilja_efimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m18/father", "ilja_efimovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f1/father", "ilja_efimovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m5/father", "ilja_efimovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m17/relative1", "ilja_efimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/7/member4", "ilja_efimovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f13/relative1", "ilja_efimovich_chirkov"))

# ai: Фамилию пишут «Чирков», реже «Чурков».
person("kuzma_dementievich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/3/member5", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m2/godfather", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/4/groom", "kuzma_dementievich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member8", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m9/godfather", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m20/godfather", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f2/father", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f12/father", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f14/father", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/2/witness2", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-400/1828/death/m12/relative1", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f30/father", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m44/godfather", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-402/1831/death/f8/relative1", "kuzma_dementievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member3", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f20/father", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/8/witness2", "kuzma_dementievich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/2/witness2", "kuzma_dementievich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/2/witness2", "kuzma_dementievich_chirkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f26/father", "kuzma_dementievich_churkov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/6/witness3", "kuzma_dementievich_churkov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/16/witness3", "kuzma_dementievich_chirkov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m29/father", "kuzma_dementievich_chirkov"),
       name=Name(surname="Чирков", aliases=["Чурков"]))

# ai: Фамилию пишут «Чиркова», реже «Чуркова».
person("anna_daniilovna",
       mention("r1:Журавкино/57-1-394/1815/marriage/4/bride", "anna_daniilovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member9", "anna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member4", "anna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f20/mother", "anna_daniilovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f20/godmother", "anna_daniilovna_chirkova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f26/mother", "anna_daniilovna_churkova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m29/mother", "anna_daniilovna_chirkova"),
       name=Name(surname="Чиркова", aliases=["Чуркова"]))

person("evdokija_grigorevna",
       mention("r1:Журавкино/57-1-396/1819/birth/f6/child", "evdokija_grigorevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member4", "evdokija_grigorevna"),
       mention("r1:Журавкино/57-6-181/1838/marriage/1/bride", "evdokija_grigorevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m7/mother", "evdokija_grigorevna_chirkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m19/mother", "evdokija_grigorevna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m28/mother", "evdokija_grigorevna"))

person("panteleimon_dementievich_chirkov",
       mention("r1:Журавкино/57-1-396/1819/birth/m13/child", "panteleimon_dementievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member11", "panteleimon_dementievich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/1/groom", "panteleimon_dementievich_chirkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m7/father", "panteleimon_dementievich_chirkov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m19/father", "panteleimon_dementievich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m28/father", "panteleimon_dementievich"))

person("mitrofan_efimovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m14/child", "mitrofan_efimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/7/member7", "mitrofan_efimovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/2/groom", "mitrofan_efimovich_chirkov"))
