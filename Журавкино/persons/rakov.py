# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("evdokija_grigorevna_rakova",
       mention("r1:Журавкино/57-7-81/1907/birth/m130/mother", "evdokija_grigorevna_rakova"),
       mention("r1:Журавкино/57-8-87/1914/birth/m12/mother", "evdokija_grigorevna_rakova"))

person("sergej_ionovich_rakov",
       mention("r1:Журавкино/57-7-81/1907/birth/m130/father", "sergej_ionovich_rakov"),
       mention("r1:Журавкино/57-8-87/1914/birth/m12/father", "sergej_ionovich_rakov"))
