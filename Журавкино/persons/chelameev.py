# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("feoktist_perfilovich_chelameev",
       mention("r1:Журавкино/57-6-118/1826/birth/m10/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m8/relative1", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f16/father", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m35/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m33/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f18/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member8", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f21/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m7/father", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m39/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m31/father", "feoktist_perfilovich_chelameev"),
       mention("r1:Журавкино/57-6-181/1838/death/m21/relative1", "feoktist_perfilovich_chelameev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m31/godfather", "feoktist_perfilovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f32/father", "feoktist_perfilovich_chelameev"),
       mention("r1:Журавкино/57-1-406/1840/death/f6/relative1", "feoktist_grigorevich_chelomeev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m16/father", "feoktist_perfilovich_chelameev"),
       mention("r1:Журавкино/57-6-245/1843/death/m27/relative1", "feoktist_perfilovich_chelameev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f15/godfather", "feoktist_perfilovich_chelameev"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member3", "feoktist_perfilovich"),
       name=Name(surname="Челамеев", aliases=["Челомеев", "Григорьевич"]))

person("feodosija_nikiforovna_chelameeva",
       mention("r1:Журавкино/12-1-1385/1834/household/21/member9", "feodosija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m7/mother", "feodosija_nikiforovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m31/mother", "feodosija_nikiforovna_chelameeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f32/mother", "feodosija_nikiforovna_chelameeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/m16/mother", "feodosija_nikiforovna_chelameeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member9", "feodosija_nikiforovna"))

person("anton_feoktistovich_chelameev",
       mention("r1:Журавкино/57-6-172/1837/birth/m31/child", "anton_feoktistovich_chelameev"),
       mention("r1:Журавкино/57-6-181/1838/death/m21/deceased", "anton_feoktistovich_chelameev"))

person("evdokija__chelameeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f32/child", "evdokija_feoktistovna_chelameeva"),
       mention("r1:Журавкино/57-1-406/1840/death/f6/deceased", "evdokija_feoktistovna"),
       name=Name(aliases=["Челомеева"]))
