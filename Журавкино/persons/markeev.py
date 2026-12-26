# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жена Анания Степановича Маркова; в ревизии 1834 года записана с мужем и его отцом Степаном
# ai: (двор 73), умерла в 1843-м (женская № 1).
person("feodosija_savelievna_2",
       mention("r1:Журавкино/12-1-1385/1834/household/73/member12", "feodosija"),
       mention("r1:Журавкино/57-6-172/1837/birth/f11/mother", "feodosija_savelevna"),
       mention("r1:Журавкино/57-6-245/1843/death/f1/deceased", "feodosija_savelevna_markeeva"))

person("fevronija_evtihievna_markeeva",
       mention("r1:Журавкино/57-6-181/1838/birth/f19/child", "fevronija_evtihievna_markeeva"),
       mention("r1:Журавкино/57-6-225/1841/death/f15/deceased", "fevronija_evtihievna"))

person("nikita_mihajlovich_markeev",
       mention("r1:Журавкино/57-6-245/1843/birth/m15/child", "nikita_mihajlovich_markeev"),
       mention("r1:Журавкино/57-6-245/1843/death/m21/deceased", "nikita_mihajlovich_markeev"))

person("karp_mihajlovich_markeev",
       mention("r1:Журавкино/57-1-413/1845/birth/m42/child", "karp_mihajlovich_markeev"),
       mention("r1:Журавкино/57-1-416/1846/death/m12/deceased", "karp_mihajlovich_markeev"))

person("matrona_stepanovna_markeeva",
       mention("r1:Журавкино/57-6-225/1841/birth/m20/godmother", "matrona_stepanovna_markeeva"),
       mention("r1:Журавкино/57-6-245/1843/birth/m15/godmother", "matrona_stepanovna_markeeva"))
