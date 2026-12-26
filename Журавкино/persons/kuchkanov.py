# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("anastasija_ivanovna_kuchkanova",
       mention("r1:Журавкино/57-7-81/1907/birth/m74/mother", "anastasija_ivanovna_kuchkanova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/388/person", "anastasija_ivanovna_kuchkalova"),
       name=Name(aliases=["Кучкалова"]))

person("konstantin_stepanovich_kuchkanov",
       mention("r1:Журавкино/57-7-81/1903/marriage/10/witness4", "konstantin_kuchkanov"),
       mention("r1:Журавкино/57-7-81/1907/marriage/4/witness4", "konstantin_kuchkanov"),
       mention("r1:Журавкино/57-7-81/1907/birth/m74/father", "konstantin_stepanovich_kuchkanov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/387/person", "konstantin_stepanovich_kuchkalov"),
       name=Name(aliases=["Кучкалов"]))
