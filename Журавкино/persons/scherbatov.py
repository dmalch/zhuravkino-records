# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Крестила у Феодота Мануиловича Мещерякова и Варвары Фёдоровны в Авдалове: в 1840 году (женская
# ai: № 20) она «Филина», в 1842-м (женская № 26) «Щербатова».
person("akilina_ivanovna_filina",
       mention("r1:Журавкино/57-1-406/1840/birth/f20/godmother", "akilina_ivanovna_filina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f26/godmother", "akilina_ivanovna_scherbatova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m29/godmother", "akilina_ivanovna_scherbatova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m33/godmother", "akilina_ivanovna_scherbatova"),
       name=Name(aliases=["Щербатова"]))
