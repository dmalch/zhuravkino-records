# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ivan_alekseevich_vilkov",
       mention("r1:Журавкино/57-1-394/1815/birth/m2/child", "ivan_alekseevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member9", "ivan_alekseevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member5", "ivan_alekseevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m12/father", "ivan_alekseevich_vilkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f8/father", "ivan_alekseevich_volkov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f4/godfather", "ivan_alekseevich_volkov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m9/father", "ivan_alekseevich_volkov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/6/witness4", "ivan_alekseevich_volkov"),
       name=Name(surname="Вилков", aliases=["Волков"]))
