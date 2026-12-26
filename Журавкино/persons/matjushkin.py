# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("marfa_vlasovna",
       mention("r1:Журавкино/12-1-1378/1834/household/5/member8", "marfa_vlasovna"),
       mention("r1:Журавкино/57-6-168/1836/marriage/7/bride", "marfa_vlasovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m33/mother", "marfa_vlasovna_matjushkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m29/mother", "marfa_vlasovna"))

# ai: Матюшкин, фамилию пишут и «Матюшин».
person("tihon_matveevich",
       mention("r1:Журавкино/12-1-1378/1834/household/4/member6", "tihon_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/7/groom", "tihon_matveevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m33/father", "tihon_matveevich_matjushkin"),
       mention("r1:Журавкино/57-1-406/1840/death/m3/relative1", "tihon_matveevich_matjushin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m29/father", "tihon_matveevich"),
       name=Name(aliases=["Матюшин"]))

# ai: Сын Тихона Матвеевича: родился 22.12.1839, умер 15.02.1840, «2 месяца». Фамилию пишут
# ai: «Матюшкин» и «Матюшин».
person("izot_tihonovich_matjushkin",
       mention("r1:Журавкино/57-1-405/1839/birth/m33/child", "izot_tihonovich_matjushkin"),
       mention("r1:Журавкино/57-1-406/1840/death/m3/deceased", "izot_tihonovich_matjushin"),
       name=Name(aliases=["Матюшин"]))

person("matvej_matveevich_matjushkin",
       mention("r1:Журавкино/57-1-405/1839/birth/f24/godfather", "matvej_matveevich_matjushkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/14/witness1", "matvej_matveevich_matjushkin"))
