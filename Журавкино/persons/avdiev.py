# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("darja_daniilovna",
       mention("r1:Журавкино/57-6-79а/1812/marriage/1/bride", "darja_daniilovna"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/9/member4", "darja"),
       mention("r1:Журавкино/57-6-124/1827/marriage/14/witness4", "darja_daniilovna"),
       mention("r1:Журавкино/57-6-131/1829/marriage/4/witness4", "darja_daniilovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f20/mother", "darja_daniilovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/8/member7", "darja"),
       mention("r1:Журавкино/57-6-168/1836/birth/f2/godmother", "darja_daniilovna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/3/witness4", "darja_daniilovna"),
       mention("r1:Журавкино/57-6-181/1838/marriage/1/witness4", "darja_daniilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m9/godmother", "darja_daniilovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m24/godmother", "darja_daniilovna_avdieva"))

person("fedor_nikitich_avdiev",
       mention("r1:Журавкино/57-1-409/1842/marriage/2/witness4", "fedor_nikitich_avdiev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/6/witness3", "fedor_nikitich_avdiev"))
