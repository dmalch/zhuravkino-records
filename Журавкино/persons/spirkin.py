# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("ekaterina_savelievna",
       mention("r1:Журавкино/57-6-100/1820/birth/f17/child", "ekaterina_savelevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7б/member4", "ekaterina_savelevna"),
       mention("r1:Журавкино/57-6-181/1838/marriage/5/bride", "ekaterina_savelevna"),
       mention("r1:Журавкино/57-6-225/1841/birth/f41/mother", "ekaterina_savelevna_spirkina"))

person("sevastjan_petrovich_spirkin",
       mention("r1:Журавкино/12-1-1378/1834/household/8а/member2", "sevastjan_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/5/groom", "sevastjan_petrovich_spirkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f41/father", "sevastjan_petrovich_spirkin"))
