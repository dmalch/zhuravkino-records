# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("akilina_pavlovna_kirkova",
       mention("r1:Журавкино/57-7-81/1907/birth/f100/godmother", "akilina_pavlovna_kirkova"),
       mention("r1:Журавкино/57-8-87/1909/birth/m59/mother", "akilina_pavlovna_kirkova"),
       mention("r1:Журавкино/57-8-87/1914/birth/m122/godmother", "akilina_pavlovna_kirkova"),
       mention("r1:Журавкино/57-8-87/1914/birth/m133/godmother", "akilina_pavlovna_kirkova"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m74/mother", "akilina_pavlovna_kirkova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/401/person", "akilina_pavlovna_kirkova"))

person("aleksej_vasilevich_kirkov",
       mention("r1:Журавкино/57-8-87/1909/birth/m59/father", "aleksej_vasilevich_kirkov"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m74/father", "aleksej_vasilevich_kirkov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/400/person", "aleksej_vasilevich_kirkov"))

person("anastasija_vasilevna_kirkova",
       mention("r1:Журавкино/57-8-87/1909/birth/m59/godmother", "anastasija_vasilevna_kirkova"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m74/godmother", "anastasija_vasilevna_kirkova"))
