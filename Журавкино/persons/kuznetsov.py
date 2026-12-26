# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("andrej_ivanovich_kuznetsov",
       mention("r1:Журавкино/57-6-225/1841/marriage/14/witness4", "andrej_ivanovich_kuznetsov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/5/witness1", "andrej_ivanovich_kuznetsov"))

person("mihail_ivanovich_kuznetsov",
       mention("r1:Журавкино/57-1-405/1839/birth/m33/godfather", "mihail_ivanovich_kuznetsov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f33/godfather", "mihail_ivanovich_kuznetsov"))
