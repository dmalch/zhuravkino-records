# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Ярмошкин, родился в 1819 году; отец в 1840-м (женская № 14), поручитель на венчании 5.11.1839.
person("vlas_mitrofanovich",
       mention("r1:Журавкино/57-1-396/1819/birth/m5/child", "vlas_mitrofanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member14", "vlas_mitrofanovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/11/witness2", "vlas_mitrofanovich_jarmoshkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f14/father", "vlas_mitrofanovich_jarmoshkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m1/father", "vlas_mitrofanovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m20/relative1", "vlas_mitrofanovich"))

person("matrona_mihajlovna_jarmoshkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f14/mother", "matrona_mihajlovna_jarmoshkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m1/mother", "matrona_mihajlovna"))
