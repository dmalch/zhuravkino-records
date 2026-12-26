# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("fedor_ivanovich_agashkin",
       mention("r1:Журавкино/57-6-79а/1812/birth/m3/child", "fedor_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/1/groom", "fedor_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m29/father", "fedor_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/2/member3", "fedor_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m35/father", "fedor_ivanovich_agashkin"),
       mention("r1:Журавкино/57-6-172/1837/death/m8/relative1", "fedor_ivanovich_agashkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f32/father", "fedor_ivanovich_agashkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/2/member2", "fedor_ivanovich"))

person("vassa_mihajlovna_agashkina",
       mention("r1:Журавкино/57-6-124/1827/marriage/1/bride", "vassa_mihajlovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m29/mother", "vassa_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/2/member4", "vassa"),
       mention("r1:Журавкино/57-6-168/1836/birth/m35/mother", "vassa_mihajlovna_agashkina"),
       mention("r1:Журавкино/57-6-172/1837/marriage/15/witness4", "vassa_mihajlovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f32/mother", "vassa_mihajlovna_agashkina"))

person("luka_fedorovich_agashkin",
       mention("r1:Журавкино/57-6-168/1836/birth/m35/child", "luka_fedorovich_agashkin"),
       mention("r1:Журавкино/57-6-172/1837/death/m8/deceased", "luka_fedorovich_agashkin"))
