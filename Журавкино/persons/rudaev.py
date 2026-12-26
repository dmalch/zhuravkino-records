# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("anton_egorovich_3",
       mention("r1:Журавкино/57-6-105/1822/birth/f17/godfather", "anton_egorovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m22/godfather", "anton_egorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m13/godfather", "anton_egorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m10/godfather", "anton_egorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f17/godfather", "anton_egorovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/f8/godfather", "anton_egorovich_rudaev"))
