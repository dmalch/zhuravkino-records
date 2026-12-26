# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("marija_nikiforovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member5", "marija"),
       mention("r1:Журавкино/57-6-148/1832/birth/f9/mother", "marija_nikiforovna_shabrova"),
       mention("r1:Журавкино/57-6-153/1833/birth/m15/godmother", "marija_nikiforovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member7", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m9/mother", "marija_nikiforovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m38/godmother", "marija_nikiforovna"))

person("ilja_nikiforovich_shabrov",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member4", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f15/father", "ilja_nikitich"),
       mention("r1:Журавкино/57-6-102/1821/death/f2/relative1", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f1/father", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f28/father", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m22/father", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m4/relative1", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f9/father", "ilja_nikiforovich_shabrov"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member2", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m9/father", "ilja_nikiforovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m3/deceased", "ilja_nikiforovich"),
       name=Name(patronymic="Никифорович", aliases=["Никитич"]))

person("agrippina_ilinichna_shabrova",
       mention("r1:Журавкино/57-6-148/1832/birth/f9/child", "agrippina_ilinichna_shabrova"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member10", "agrippina_ilinichna"))

person("petr_nikiforovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member6", "petr_nikiforovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f8/father", "petr_nikiforovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m27/godfather", "petr_nikiforovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/2/witness1", "petr_nikiforovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f18/godfather", "petr_nikiforovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member4", "petr_nikiforovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f1/father", "petr_nikiforovich_shabrov"))

person("efrosinija",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member4", "efrosinija_onufrievna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member11", "efrosinija"),
       mention("r1:Журавкино/57-1-405/1839/birth/f1/mother", "efrosinija_onufrievna_shabrova"))
