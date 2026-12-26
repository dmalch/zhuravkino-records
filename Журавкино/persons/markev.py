# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Родилась 13.10.1842 (женская № 31), умерла 30.04.1843 (женская № 7), «полгода». Мать в двух
# ai: записях названа по-разному: «Минаевна» и «Матвеевна».
person("praskovja__markeva",
       mention("r1:Журавкино/57-1-409/1842/birth/f31/child", "praskovja_markeva"),
       mention("r1:Журавкино/57-6-245/1843/death/f7/deceased", "praskovja"))
