# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("fedor_vasilevich_pushkin",
       mention("r1:Журавкино/57-7-81/1907/marriage/24/groom", "fedor_vasilevich_pushkin"),
       mention("r1:Журавкино/57-8-87/1914/birth/f23/father", "fedor_vasilevich_pushkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/566/person", "fedor_vasilevich_pushkin"))

person("praskovja_karpovna_pushkina",
       mention("r1:Журавкино/57-7-81/1907/marriage/24/bride", "praskovja_karpovna_sandina"),
       mention("r1:Журавкино/57-8-87/1914/birth/f23/mother", "praskovja_karpovna_pushkina"),
       mention("r1:Журавкино/57-8-87/1914/birth/f87/godmother", "praskovja_karpovna_pushkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/567/person", "praskovja_karpovna_pushkina"))
