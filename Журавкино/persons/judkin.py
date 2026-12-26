# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Known, Name, mention, person

# ai: Урождённая Сандина, дочь Григория: так она названа в 1911 году; Юдкина — по мужу, в 1915-м.
person("praskovja_grigorevna_judkina",
       mention("r1:Журавкино/57-8-87/1911/birth/m32/godmother", "praskovja_grigorevna_sandina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f100/godmother", "praskovja_grigorevna_judkina"),
       name=Name(surname="Юдкина"),
       known=[Known(Name(maiden="Сандина"))])
