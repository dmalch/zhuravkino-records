# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("georgij_maksimovich",
       mention("r1:Журавкино/12-1-229/1795/household/50/member6", "egor_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/56/member1", "egor_maksimovich"),
       mention("r1:Журавкино/57-6-225/1841/death/m3/deceased", "egor_maksimovich_matasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/64/member1", "egor_maksimovich"))
