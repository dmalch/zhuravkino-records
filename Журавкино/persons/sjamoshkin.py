# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("maksim_feofanovich_sjamoshkin",
       mention("r1:Журавкино/57-6-225/1841/birth/m3/child", "maksim_feofanovich_sjamoshkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m5/deceased", "maksim_feofanovich_sjamoshkin"))

person("marfa_ivanovna_sjamoshkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f1/godmother", "marfa_ivanovna_sjamoshkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m3/godmother", "marfa_ivanovna_sjamoshkina"))
