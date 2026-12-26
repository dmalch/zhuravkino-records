# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("fedot_ivanovich_sysoev",
       mention("r1:Журавкино/57-1-405/1839/birth/f16/father", "fedot_ivanovich_sysoev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f17/father", "fedot_ivanovich_sysoev"),
       mention("r1:Журавкино/57-1-405/1839/death/f16/relative1", "fedot_ivanovich_sysoev"),
       mention("r1:Журавкино/57-1-405/1839/death/f17/relative1", "fedot_ivanovich_sysoev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f7/godfather", "fedot_ivanovich_sysoev"))

person("pelageja_petrovna_sysoeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f16/mother", "pelageja_petrovna_sysoeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f17/mother", "pelageja_petrovna_sysoeva"))

# ai: Близнец Гликерии: в книге 1839 года их записи о рождении стоят рядом, женские № 16 и 17. Обе
# ai: умерли 11.11.1839, «полгода».
person("elena_fedotovna_sysoeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f17/child", "elena_fedotovna_sysoeva"),
       mention("r1:Журавкино/57-1-405/1839/death/f17/deceased", "elena_fedotovna"))

person("glikerija_fedotovna_sysoeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f16/child", "glikerija_fedotovna_sysoeva"),
       mention("r1:Журавкино/57-1-405/1839/death/f16/deceased", "glikerija_fedotovna"))
